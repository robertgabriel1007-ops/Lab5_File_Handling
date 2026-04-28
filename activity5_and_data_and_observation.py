# Step 1: Import Path from pathlib
from pathlib import Path

# Step 2: Define a custom folder in your Documents directory
output_dir = Path.home() / "Documents" / "Gamas_Activity_5"
output_dir.mkdir(exist_ok=True) # Creates folder if missing

# Step 3: Define the file path
file_path = output_dir / "Act5_example.txt"

# Step 4: Write text to the file
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, Welcome to Python Programming!\n")
    file.write("File saved safely with pathlib.\n")
    file.write("Python makes file handling easy!\n")
 
# Step 5: Confirm that the file is saved
print(f"File saved to: {file_path.resolve()}")

from pathlib import Path

file_path = Path.home() / "Documents" / "Gamas_Activity_5" / "Act5_example.txt"

# Step 1: Read the entire file
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("FILE CONTENT:\n", content)

# Step 2: Read line by line
from pathlib import Path

file_path = Path.home() / "Documents" / "Gamas_Activity_5" / "Act5_example.txt"

# Step 1: Read the entire file
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("FILE CONTENT:\n", content)

# Step 2: Read line by line
with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        words = line.split()
        print(f"Line {line_number} has {len(words)} words")

# TRY IT: list of lines to add
lines_to_add = [
    "\nFirst extra line",
    "\nSecond extra line",
    "\nThird extra line"
]

# Step 1: Append multiple lines using writelines
with open(file_path, "a", encoding="utf-8") as file:
    file.writelines(lines_to_add)

# Step 2: Append single line
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nThis line was added!")

# Step 3: Confirm
print("Data appended successfully.")

from pathlib import Path
from datetime import datetime
import shutil

# ===============================
# WORKING DIRECTORY
# ===============================
backup_dir = Path.home() / "Documents" / "Gamas_Activity_5"
backup_dir.mkdir(exist_ok=True)

# ===============================
# WRITE WITH BACKUP + OPTION
# ===============================
def write_with_backup(filename: str, content: str):
    file_path = backup_dir / filename

    # Ask user overwrite or append
    choice = input("\nType 'o' to overwrite or 'a' to append: ")
    mode = "a" if choice == "a" else "w"

    # Create backup if file exists (only for overwrite case safety)
    if file_path.exists() and mode == "w":
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_path = file_path.with_name(
            f"{file_path.stem}_Gamas_backup_{timestamp}{file_path.suffix}"
        )

        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")

    # Write file
    with open(file_path, mode, encoding="utf-8") as file:
        file.write(content + "\n")

    print(f"File saved: {file_path.name}")


# ===============================
# READ FILE + WORD COUNT
# ===============================
def read_file(filename: str):
    file_path = backup_dir / filename

    print("\n=== FILE CONTENT ===")
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

    print("\n=== LINE WORD COUNT ===")
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            words = line.split()
            print(f"Line {line_number} has {len(words)} words")


# ===============================
# LIST BACKUPS (TRY IT)
# ===============================
def list_backups(filename: str):
    print(f"\nBackups for {filename}:")
    for backup in backup_dir.glob(f"{Path(filename).stem}*backup*"):
        print("-", backup.name)


# ===============================
# DEMO RUN
# ===============================
print("=== FILE OPERATIONS DEMO ===")

write_with_backup("demo.txt", "Initial content")
write_with_backup("demo.txt", "Updated content")

read_file("demo.txt")

print("\n=== BACKUP FILES ===")
for backup in backup_dir.glob("*backup*"):
    print("-", backup.name)

list_backups("demo.txt")

from pathlib import Path
from datetime import datetime
import shutil

# ===============================
# WORKING DIRECTORY
# ===============================
backup_dir = Path.home() / "Documents" / "Gamas_Activity_5"
backup_dir.mkdir(exist_ok=True)

# ===============================
# FILE MANAGER FUNCTION
# ===============================
def file_manager():
    file_name = input("Enter filename (e.g., notes.txt): ")
    file_path = backup_dir / file_name

    while True:
        print("\n--- MENU ---")
        print("1. Write to file")
        print("2. Append to file")
        print("3. Read file")
        print("4. Backup file")
        print("5. Exit")
        print("6. List backup files")

        choice = input("Choose an option (1-6): ")

        # WRITE FILE
        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        # APPEND FILE
        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended.")

        # READ FILE
        elif choice == "3":
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    print("\nFILE CONTENT:\n")
                    print(f.read())
            else:
                print("File not found.")

        # BACKUP FILE
        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                backup_file = file_path.with_name(
                    f"{file_path.stem}_backup_{timestamp}{file_path.suffix}"
                )

                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. File does not exist.")

        # EXIT
        elif choice == "5":
            print("Exiting the file manager.")
            break

        # LIST BACKUPS
        elif choice == "6":
            backups = list(backup_dir.glob("*backup*"))
            print("\nBackup files:")
            if backups:
                for b in backups:
                    print(b.name)
            else:
                print("No backup files found.")

        else:
            print("Invalid choice. Please try again.")

# ===============================
# RUN PROGRAM
# ===============================
if __name__ == "__main__":
    file_manager()


    # %%
    # Create and Write to a File
from pathlib import Path

student_id = "2025-0925"
student_name = "Robert Gabriel A. Gamas"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"
file_path.write_text(
    f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!"
)

print(f"File created and text written at: {file_path}")
# %%
# Read File Content
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
file_path = documents_path / f"intro_{student_id}.txt"

if file_path.exists():
    content = file_path.read_text(encoding="utf-8")
    print(content)
else:
    print("File not found. Make sure it was created first.")
# %%
# Append to a File
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"intro_{student_id}.txt"

if file_path.exists():
    with file_path.open("a", encoding="utf-8") as f:
        f.write("\nThis is a new line.")
    print(f"Line appended to: {file_path}")
else:
    print("File not found. Please create the file first.")
# %%
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"lines_{student_id}.txt"

lines = ["Line 1", "Line 2", "Line 3"]
with file_path.open("w") as f:
    f.write("\n".join(lines))

print(f"Multiple lines written to: {file_path}")
# %%
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"lines_{student_id}.txt"

with file_path.open("r") as f:
    for line in f:
        print(line.strip())
# %%
from pathlib import Path

student_id = "2025-0925"
student_name = "Robert Gabriel A. Gamas"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"lines_{student_id}.txt"

text = file_path.read_text()
word_count = len(text.split())

print(f"{student_name} (ID: {student_id}) - Word count in file '{file_path.name}': {word_count}")
# %%
from pathlib import Path

student_id = "2025-0925"
student_name = "Robert Gabriel A. Gamas"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(
    f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!"
)

print(f"File created and text written at: {file_path}")
# %%
import shutil
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"

src = documents_path / f"intro_{student_id}.txt"
dst = documents_path / f"intro_copy_{student_id}.txt"

shutil.copy(src, dst)

print(f"File copied successfully from {src.name} to {dst.name}.")
# %%
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"

old_file = documents_path / f"intro_copy_{student_id}.txt"
new_file = documents_path / f"intro_renamed_{student_id}.txt"

old_file.rename(new_file)

print(f"File renamed successfully from {old_file.name} to {new_file.name}.")
# %%
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
file_path = documents_path / f"intro_renamed_{student_id}.txt"

if file_path.exists():
    file_path.unlink()
    print(f"File deleted successfully from: {file_path}")
else:
    print(f"No file found to delete at: {file_path}")
# %%
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
new_dir = documents_path / f"data_{student_id}"

new_dir.mkdir(parents=True, exist_ok=True)

print(f"Subdirectory created at: {new_dir}")
# %%
import json
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
data_dir = documents_path / f"data_{student_id}"
data_dir.mkdir(parents=True, exist_ok=True)

data = {
    "name": "Robert Gabriel A. Gamas",
    "age": 21,
    "course": "Python Programming"
}

file_path = data_dir / f"student_{student_id}.json"

with file_path.open("w") as f:
    json.dump(data, f, indent=4)

print(f"JSON file written at: {file_path}")
# %%
import json
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"data_{student_id}" / f"student_{student_id}.json"

with file_path.open("r") as f:
    data = json.load(f)

print(data)
# %%
import csv
from pathlib import Path

student_id = "2025-0925"
student_name = "Robert Gabriel A. Gamas"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"
file_path = documents_path / f"students_{student_id}.csv"

rows = [
    ["Name", "Student ID", "Score"],
    ["Anna", "2025-1001", 90],
    ["Ben", "2025-1002", 85],
    [student_name, student_id, 95]
]

with file_path.open("w", newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"CSV file created at: {file_path}")
# %%
import csv
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"students_{student_id}.csv"

with file_path.open("r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
# %%
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"missing_file_{student_id}.txt"

try:
    print(file_path.read_text())
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")
# %%
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"

txt_files = list(documents_path.glob("*.txt"))

print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path}")

for file in txt_files:
    print(file.name)
# %%
import os
import time
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"intro_{student_id}.txt"

if file_path.exists():
    stat = file_path.stat()
    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    print(f"File {file_path.name} not found for Student ID: {student_id}")
# %%
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"lines_{student_id}.txt"

if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

lines = file_path.read_text().splitlines()

with file_path.open("w") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print(f"Lines formatted and updated in file: {file_path}")
# %%
from pathlib import Path

student_id = "2025-0925"

file_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling" / f"lines_{student_id}.txt"

if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

lines = file_path.read_text().splitlines()
lines.reverse()

with file_path.open("w") as f:
    f.write("\n".join(lines))

print(f"File lines reversed for Student ID: {student_id}")
# %%
from pathlib import Path

student_id = "2025-0925"

documents_path = Path.home() / "Documents" / "RG Gamas" / "Lab5_File_Handling"

f1 = documents_path / f"intro_{student_id}.txt"
f2 = documents_path / f"lines_{student_id}.txt"
merged = documents_path / f"merged_{student_id}.txt"

if not f1.exists():
    f1.write_text(f"Welcome {student_id} to File Handling in Python!")
    print(f"Sample intro file created for Student ID: {student_id}")

if not f2.exists():
    f2.write_text("Line 1\nLine 2\nLine 3")
    print(f"Sample lines file created for Student ID: {student_id}")

with merged.open("w") as mf:
    mf.write(f1.read_text())
    mf.write("\n")
    mf.write(f2.read_text())

print(f"Files merged successfully for Student ID: {student_id}")
# %%
