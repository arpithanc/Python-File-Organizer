
from pathlib import Path
import shutil
from datetime import datetime

# File categories
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".java", ".html", ".css", ".js", ".cpp"]
}

REPORT_NAME = "organization_report.txt"


def get_category(extension):
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def preview_files(files):
    print("\n" + "=" * 45)
    print("       FILE ORGANIZATION PREVIEW")
    print("=" * 45)

    for file in files:
        category = get_category(file.suffix.lower())
        print(f"{file.name} -> {category}/")

    print("=" * 45)

    choice = input(
        "\nDo you want to continue? (yes/no): "
    ).strip().lower()

    return choice == "yes"


def organize_files():

    print("=" * 45)
    print("          PYTHON FILE ORGANIZER")
    print("=" * 45)

    folder_path = input(
        "\nEnter folder path to organize: "
    ).strip().strip('"')

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("\nError: Please enter a valid folder!")
        return

    files = [
        item for item in folder.iterdir()
        if item.is_file() and item.name != REPORT_NAME
    ]

    if not files:
        print("\nNo files found in this folder!")
        return

    # Show preview before organizing
    if not preview_files(files):
        print("\nOrganization cancelled. No files were moved.")
        return

    organized_count = 0
    skipped_count = 0
    activity = []

    for file in files:

        extension = file.suffix.lower()
        category = get_category(extension)

        destination = folder / category
        destination.mkdir(exist_ok=True)

        new_path = destination / file.name

        if new_path.exists():
            print(f"Skipped duplicate: {file.name}")
            skipped_count += 1
            activity.append(f"Skipped: {file.name}")
            continue

        shutil.move(str(file), str(new_path))

        print(f"Organized: {file.name} -> {category}/")
        organized_count += 1
        activity.append(
            f"Organized: {file.name} -> {category}/"
        )

    # Generate activity report
    report_path = folder / REPORT_NAME

    with report_path.open("w", encoding="utf-8") as report:
        report.write(
            "PYTHON FILE ORGANIZER - ACTIVITY REPORT\n"
        )
        report.write("=" * 45 + "\n")
        report.write(f"Date and Time: {datetime.now()}\n")
        report.write(f"Selected Folder: {folder}\n\n")

        report.write(f"Files Organized: {organized_count}\n")
        report.write(f"Files Skipped: {skipped_count}\n\n")

        report.write("ACTIVITY DETAILS\n")
        report.write("-" * 45 + "\n")

        for item in activity:
            report.write(item + "\n")

        report.write(
            "\nOrganization completed successfully!\n"
        )

    print("\n" + "=" * 45)
    print("           ORGANIZATION REPORT")
    print("=" * 45)
    print(f"Files organized: {organized_count}")
    print(f"Files skipped: {skipped_count}")
    print(f"Report saved: {report_path}")
    print("\nOrganization completed successfully!")


if __name__ == "__main__":
    organize_files()
