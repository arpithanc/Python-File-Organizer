
from pathlib import Path
import shutil

# Desktop test folder
folder = Path.home() / "Desktop" / "TestFiles"

def organize_files():
    # Check whether the folder exists
    if not folder.exists():
        print("TestFiles folder not found!")
        return

    files = [item for item in folder.iterdir() if item.is_file()]

    if not files:
        print("No files found to organize!")
        return

    # Organize files by extension
    for file in files:
        extension = file.suffix.lower().replace(".", "")

        if not extension:
            extension = "Other"

        destination = folder / extension
        destination.mkdir(exist_ok=True)

        new_path = destination / file.name

        # Avoid overwriting an existing file
        if new_path.exists():
            print(f"Skipped duplicate: {file.name}")
            continue

        shutil.move(str(file), str(new_path))
        print(f"Organized: {file.name} -> {extension}/")

    print("\nFiles organized successfully!")


if __name__ == "__main__":
    organize_files()
