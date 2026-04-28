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