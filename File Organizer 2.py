#!/usr/bin/env python3
import argparse
import shutil
from pathlib import Path
from collections import defaultdict
import sys
import os

def get_category(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    categories = {
        '.pdf': 'Documents', '.doc': 'Documents', '.docx': 'Documents',
        '.txt': 'Documents', '.md': 'Documents', '.xlsx': 'Documents', '.csv': 'Documents',
        '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images', '.gif': 'Images', '.webp': 'Images',
        '.mp4': 'Videos', '.mov': 'Videos', '.mkv': 'Videos',
        '.mp3': 'Audio', '.wav': 'Audio',
        '.zip': 'Archives', '.rar': 'Archives', '.7z': 'Archives',
        '.py': 'Code', '.js': 'Code', '.html': 'Code', '.css': 'Code',
    }
    return categories.get(ext, 'Other')

def organize_files(source_dir: Path, dry_run: bool = False):
    if not source_dir.exists():
        print(f"❌ Error: Folder '{source_dir}' not found.")
        return

    stats = defaultdict(int)
    moved = 0
    print(f"📂 Organizing: {source_dir}\n")

    # ← ADD POINT 4 HERE, before the loop starts
    file_count = sum(1 for f in source_dir.iterdir() if f.is_file())
    if file_count > 50 and not dry_run:
        confirm = input(f"⚠️ About to move {file_count} files. Continue? (y/n): ")
        if confirm.lower() != 'y':
            print("Cancelled.")
            return

    for file_path in source_dir.iterdir():
        if file_path.is_file():
            category = get_category(file_path)
            target_dir = source_dir / category
            target_dir.mkdir(exist_ok=True)
            target_path = target_dir / file_path.name
            counter = 1
            while target_path.exists():
                target_path = target_dir / f"{file_path.stem}_{counter}{file_path.suffix}"
                counter += 1
            if dry_run:
                print(f"[DRY] Would move → {category}/ {file_path.name}")
            else:
                shutil.move(str(file_path), str(target_path))
                print(f"✅ Moved: {file_path.name}  →  {category}/")
            
            stats[category] += 1
            moved += 1

    print("\n" + "="*50)
    
    # ← ADD POINT 3 HERE, replacing the old print line
    label = "would be organized" if dry_run else "organized"
    print(f"🎉 Done! {moved} files {label}.")
    
    for cat, count in sorted(stats.items()):
        print(f"   {cat}: {count} files")
def main():
    parser = argparse.ArgumentParser(description="File Organizer - Drop and Run")
    parser.add_argument("directory", nargs="?", default=None,
                        help="Folder to organize (default: current folder)")
    parser.add_argument("--dry-run", action="store_true", help="Test without moving files")
    
    args = parser.parse_args()

    # If no folder given, use current folder
    if args.directory:
        source = Path(args.directory).resolve()
    else:
        source = Path.cwd()   # Current working directory

    organize_files(source, args.dry_run)

if __name__ == "__main__":
    main()