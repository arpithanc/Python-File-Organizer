# Python File Organizer 📁

A Python automation project that automatically organizes files into categorized folders and generates an activity report.

## 🚀 Features

- Automatically detects file extensions.
- Organizes files into separate categories.
- Supports Documents, Images, Videos, Audio, Archives, Code, and Others.
- Creates category folders automatically.
- Prevents overwriting duplicate filenames.
- Generates an automatic activity report.
- Records date, time, organized files, and skipped files.
-  Displays a preview of file movements before organizing.
- Allows users to cancel the operation before any files are moved.

## 🛠️ Technologies Used

- Python 3
- pathlib
- shutil
- datetime

## 📂 Project Structure

```text
Python-File-Organizer/
│
├── file_organizer.py
├── README.md
└── organization_report.txt (generated when running)
```

## ▶️ How to Run

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
py file_organizer.py
```

6. Enter the folder path you want to organize.

## 📊 Activity Report

The program automatically generates `organization_report.txt` inside the selected folder.

The report includes:

- Date and time of execution.
- Selected folder path.
- Number of files organized.
- Number of files skipped.
- Details of each organized or skipped file.

## 💡 Project Purpose

This project demonstrates Python programming, file handling, automation, and practical problem-solving skills.

## 👩‍💻 Author

**Arpitha N C**

GitHub: https://github.com/arpithanc

---

⭐ If you find this project useful, consider giving it a star!
