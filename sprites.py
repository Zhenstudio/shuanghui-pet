"""Split the published atlas into editable PNGs, rebuild it, or check a layout."""
import argparse
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
INFO = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
LAYOUT = INFO["spritesheetLayout"]
W, H = LAYOUT["cellWidth"], LAYOUT["cellHeight"]
COLS, ROWS = LAYOUT["columns"], LAYOUT["rows"]
SIZE = (W * COLS, H * ROWS)
SHEET = ROOT / INFO["spritesheetPath"]


def slots():
    for key, state in INFO["animations"].items():
        for i, duration in enumerate(state["durationsMs"]):
            if duration <= 0:
                raise ValueError("Frame duration must be positive")
            yield state["row"], i, f"{key}/{i:02}.png"
    n = LAYOUT["neutralLookFrame"]
    yield n["rowIndex"], n["columnIndex"], "neutral.png"
    for i, pose in enumerate(INFO["lookDirections"]):
        yield pose["rowIndex"], pose["columnIndex"], f"look/{i:02}.png"


def read_png(file, size):
    with Image.open(file) as image:
        if image.format != "PNG" or image.mode != "RGBA" or image.size != size:
            raise ValueError(f"{file} must be a {size} RGBA PNG")
        return image.copy()


def check(image):
    used = {(r, c): name for r, c, name in slots()}
    if len(used) != 74 or len(set(used.values())) != 74:
        raise ValueError("Expected 74 distinct frame names and positions")
    frames = {}
    for row in range(ROWS):
        for col in range(COLS):
            x, y = col * W, row * H
            frame = image.crop((x, y, x + W, y + H))
            bounds = frame.getchannel("A").getbbox()
            name = used.get((row, col))
            if bool(bounds) != bool(name):
                raise ValueError(f"Unexpected occupancy at row {row}, column {col}")
            if name:
                if bounds[0] == 0 or bounds[1] == 0 or bounds[2] == W or bounds[3] == H:
                    raise ValueError(f"{name} touches a cell boundary")
                frames[name] = frame
    if len(frames) != len(used):
        raise ValueError("Frame outside grid")
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "split", "pack"])
    parser.add_argument("--frames", type=Path, default=Path("frames"))
    parser.add_argument("--sheet", type=Path, help="Input for check/split, output for pack")
    args = parser.parse_args()
    if args.action == "pack":
        image = Image.new("RGBA", SIZE)
        for r, c, name in slots():
            image.paste(read_png(args.frames / name, (W, H)), (c * W, r * H))
        check(image)
        target = args.sheet or Path("build/spritesheet.png")
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as f:
            image.save(f, format="PNG")
        print(f"Created {target}")
        return
    frames = check(read_png(args.sheet or SHEET, SIZE))
    if args.action == "split":
        args.frames.mkdir(parents=True, exist_ok=False)
        for name, frame in frames.items():
            path = args.frames / name
            path.parent.mkdir(exist_ok=True)
            frame.save(path)
    print(f"OK: {len(frames)} occupied cells in {COLS} x {ROWS} grid")


if __name__ == "__main__":
    main()
