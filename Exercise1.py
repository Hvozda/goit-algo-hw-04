import os
import shutil
import argparse
from pathlib import Path

def copy_and_rename_files(src_dir, Path, dst_dir: Path): 
    """
    Рекурсивно обходить директорію src_dir,
    копіює файли y dst_dir, розкладаючи їх y піддиректорії за розширеннями.
    """
    try:
        for item in src_dir_iterdir():
            if item.is_dir():
                copy_and_sort_files(item, dst_dir)
            elif item.is_file():
                ext = item.suffix.lower().lstrip(".")
                target_dir = dst_dir / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target_subdir / item.name)
    except Exception as e:
        print(f"Error processing {item}: {e}")
    except PermissionError:
        print(f"Permission denied: {src_dir}")
    except FileNotFoundError:
        print(f"File not found: {src_dir}")
    except Exception as e:
        print(f"Unexpected error: {src_dir}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Copy and sort files by extension.")
    parser.add_argument("src_dir", type=Path, help="Source directory to copy files from.")
    parser.add_argument("dst_dir", type=Path, help="Destination directory to copy files to.")
    args = parser.parse_args()

    src_dir = Path(args.src_dir).resolve
    dst_dir = Path(args.dst_dir).resolve()

    if not args.src_dir.is_dir():
        print(f"Source directory {args.src_dir} does not exist or is not a directory.")
        return
    
    dst_dir.mkdir(parents=True, exist_ok=True)
    print(f"Copying files from {args.src_dir} to {args.dst_dir}...")

    copy_and_sort_files(src_dir, dst_dir)
    print("Copying completed.")

if __name__ == "__main__":
    main()
    


            


