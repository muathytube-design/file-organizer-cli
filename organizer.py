import shutil
from pathlib import Path

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mov", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
}


def organize_folder(target_path: str) -> None:
  folder = Path(target_path).expanduser().resolve()
  if not folder.exists() or not folder.is_dir():
    print("Error: Invalid folder path.")
    return

  for item in folder.iterdir():
    if item.is_file():
      ext = item.suffix.lower()
      for category, extensions in FILE_TYPES.items():
        if ext in extensions:
          dest_dir = folder / category
          dest_dir.mkdir(exist_ok=True)
          shutil.move(str(item), str(dest_dir / item.name))
          break

  print(f"Done organizing: {folder}")


if __name__ == "__main__":
  path = input("Enter folder path to organize: ").strip()
  organize_folder(path)
