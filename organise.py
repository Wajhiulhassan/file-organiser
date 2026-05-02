import os
import shutil
from pathlib import Path

# Define folder names for each file type
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'Documents': ['.pdf', '.docx', '.txt', '.md', '.xlsx', '.pptx'],
    'Archives': ['.zip', '.tar', '.gz', '.rar'],
    'Videos': ['.mp4', '.mov', '.avi', '.mkv'],
    'Music': ['.mp3', '.wav', '.aac'],
    'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java', '.json'],
    'Others': []  # anything not matched goes here
}

def organise_folder(folder_path):
    folder = Path(folder_path)
    if not folder.exists():
        print(f"Folder does not exist: {folder_path}")
        return

    # Create category folders if missing
    for cat in FILE_CATEGORIES.keys():
        (folder / cat).mkdir(exist_ok=True)

    moved_count = 0
    for item in folder.iterdir():
        if item.is_dir():
            continue  # skip existing category folders
        ext = item.suffix.lower()
        moved = False
        for cat, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                dest = folder / cat / item.name
                shutil.move(str(item), str(dest))
                print(f"Moved: {item.name} → {cat}/")
                moved_count += 1
                moved = True
                break
        if not moved:
            # move to 'Others'
            dest = folder / 'Others' / item.name
            shutil.move(str(item), str(dest))
            print(f"Moved: {item.name} → Others/")
            moved_count += 1

    print(f"\n Done! {moved_count} files organised.")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python organise.py <folder_path>")
        print("Example: python organise.py C:/Users/PC/Downloads")
    else:
        organise_folder(sys.argv[1])