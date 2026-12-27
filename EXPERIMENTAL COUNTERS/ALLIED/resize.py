import argparse
from pathlib import Path
from PIL import Image

SUPPORTED_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def batch_resize(height: int, width: int, keep_aspect: bool):
  source_dir = Path.cwd()
  output_dir = source_dir / "RESIZED"
  output_dir.mkdir(parents=True, exist_ok=True)

  target_size = (width, height)  # Pillow expects (width, height)
  count = 0

  for img_path in source_dir.iterdir():
    if img_path.is_file() and img_path.suffix.lower() in SUPPORTED_EXTS:
      with Image.open(img_path) as img:
        if keep_aspect:
          resized = img.copy()
          resized.thumbnail(target_size, Image.Resampling.LANCZOS)
        else:
          resized = img.resize(target_size, Image.Resampling.LANCZOS)

        out_path = output_dir / img_path.name
        resized.save(out_path, optimize=True)
        count += 1
        print(f"Resized: {img_path.name} -> {resized.size[1]}x{resized.size[0]}")

  print(f"\nDone! Resized {count} images into: {output_dir}")


if __name__ == "__main__":
  parser = argparse.ArgumentParser(
      description="Resize all images in the current directory."
  )
  parser.add_argument("height", type=int, help="Target height in pixels")
  parser.add_argument("width", type=int, help="Target width in pixels")
  parser.add_argument(
      "-k",
      "--keep-aspect",
      action="store_true",
      help="Preserve original aspect ratio (default: stretch to exact size)",
  )

  args = parser.parse_args()
  batch_resize(args.height, args.width, args.keep_aspect)
