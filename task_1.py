# Python 3
import argparse
import shutil
import sys
from pathlib import Path


def copy_files_recursive(src: Path, dst: Path) -> None:
    """Recursively copy files from src to dst, sorted into subfolders by file extension."""
    try:
        for entry in src.iterdir():
            try:
                if entry.is_dir():
                    copy_files_recursive(entry, dst)
                elif entry.is_file():
                    ext = entry.suffix.lower().lstrip(".") or "no_ext"
                    target_dir = dst / ext
                    target_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(entry, target_dir / entry.name)
            except Exception as e:
                print(f"Error processing '{entry}': {e}", file=sys.stderr)
    except Exception as e:
        print(f"Error listing '{src}': {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="Recursively copy files and sort them into subdirectories by extension."
    )
    parser.add_argument("src", help="Path to the source directory")
    parser.add_argument(
        "dst",
        nargs="?",
        default="dist",
        help="Path to the destination directory (default: dist)",
    )
    args = parser.parse_args()

    src = Path(args.src).resolve()
    dst = Path(args.dst).resolve()

    if not src.exists() or not src.is_dir():
        print(f"Source directory not found or not a directory: {src}", file=sys.stderr)
        sys.exit(1)

    dst.mkdir(parents=True, exist_ok=True)
    copy_files_recursive(src, dst)


if __name__ == "__main__":
    main()
