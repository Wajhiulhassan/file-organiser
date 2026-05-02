# File Organiser

A simple Python utility that automatically organizes files in a folder by type (images, documents, archives, videos, music, code, and more).

## What it does

- Scans all files in a specified folder
- Automatically sorts files by extension into category subfolders
- Creates the following categories:
  - **Images**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`
  - **Documents**: `.pdf`, `.docx`, `.txt`, `.md`, `.xlsx`, `.pptx`
  - **Archives**: `.zip`, `.tar`, `.gz`, `.rar`
  - **Videos**: `.mp4`, `.mov`, `.avi`, `.mkv`
  - **Music**: `.mp3`, `.wav`, `.aac`
  - **Code**: `.py`, `.js`, `.html`, `.css`, `.cpp`, `.java`, `.json`
  - **Others**: unmatched file types
- Creates subfolders automatically if they do not exist
- Moves files into their respective folders and prints the result

## Files

- `organise.py` — main Python script for file organization

## Requirements

- Python 3.x
- `os`, `shutil`, `pathlib` (all included in standard Python)

## How to run

1. Open PowerShell or Command Prompt.
2. Navigate to the file-organiser folder:

```powershell
cd "E:\CYBERSECURITY\All Semester\Programming Project\file-organiser"
```

3. Run:

```powershell
python organise.py C:\path\to\folder
```

Example:

```powershell
python organise.py C:\Users\PC\Desktop\test_organise
```

4. The script will organize all files and display the count of moved files.

## Output

```text
Moved: photo.jpg → Images/
Moved: report.pdf → Documents/
Moved: script.py → Code/
...
Done! 15 files organised.
```

## Notes

- Existing category subfolders (Images, Documents, etc.) are skipped, not re-organized.
- The script uses file extensions to categorize files.
- Files with unrecognized extensions go to the "Others" folder.
