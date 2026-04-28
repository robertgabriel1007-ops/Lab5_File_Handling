import os
from pathlib import Path
import csv

# ==============================
# FIX: Always use script location
# ==============================
folder_path = Path(__file__).parent

# Get all txt files in the same folder
files = list(folder_path.glob("*.txt"))

if not files:
    print("❌ No .txt files found in:", folder_path)
    exit()

results = []

# ==============================
# FILE ANALYSIS
# ==============================
for file in files:
    with open(file, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    line_count = len(lines)

    words = []
    char_count = 0

    for line in lines:
        line_words = line.split()
        words.extend(line_words)
        char_count += sum(len(word) for word in line_words)

    word_count = len(words)

    words_per_line = word_count / line_count if line_count else 0
    chars_per_word = char_count / word_count if word_count else 0

    results.append([
        file.name,
        line_count,
        word_count,
        char_count,
        round(words_per_line, 2),
        round(chars_per_word, 2)
    ])

# ==============================
# SORT BY WORD DENSITY
# ==============================
results.sort(key=lambda x: x[4], reverse=True)

# ==============================
# DISPLAY OUTPUT
# ==============================
print("\nFILE CONTENT COMPLEXITY REPORT")
print("Student: Robert Gabriel A. Gamas (2025-0925)\n")

print(f"{'Filename':30} {'Lines':6} {'Words':6} {'Characters':10} {'Words/Line':12} {'Chars/Word'}")
print("-" * 90)

for r in results:
    print(f"{r[0]:30} {r[1]:6} {r[2]:6} {r[3]:10} {r[4]:12} {r[5]}")

# ==============================
# MOST / LEAST DENSE
# ==============================
print("\nMost content-dense file:", results[0][0])
print("Least content-dense file:", results[-1][0])

# ==============================
# EXPORT CSV
# ==============================
csv_path = folder_path / "content_summary.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Filename", "Lines", "Words", "Characters", "Words/Line", "Chars/Word"])
    writer.writerows(results)

print("\nCSV saved at:", csv_path)


from pathlib import Path
import string
from collections import Counter
import csv

# =========================
# SETUP
# =========================
folder_path = Path(__file__).parent

txt_files = list(folder_path.glob("*.txt"))

# Load stopwords (if exists)
stopwords_file = folder_path / "stopwords.txt"

if stopwords_file.exists():
    with open(stopwords_file, "r", encoding="utf-8") as f:
        stopwords = set(f.read().lower().split())
else:
    stopwords = {"the", "is", "and", "to", "a", "of", "in"}

all_words = Counter()

# =========================
# PROCESS FILES
# =========================
for file in txt_files:
    if file.name.startswith("stopwords"):
        continue

    with open(file, "r", encoding="utf-8") as f:
        text = f.read().lower()

        # remove punctuation
        text = text.translate(str.maketrans("", "", string.punctuation))

        words = text.split()

        # remove stopwords
        filtered = [w for w in words if w not in stopwords]

        all_words.update(filtered)

# =========================
# OUTPUT TOP WORDS
# =========================
print("\nTOP MEANINGFUL WORDS\n")
for word, count in all_words.most_common(10):
    print(word, ":", count)

# =========================
# EXPORT CSV
# =========================
csv_path = folder_path / "word_frequency_2025-0925.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Word", "Frequency"])
    writer.writerows(all_words.most_common())

print("\nCSV saved at:", csv_path)




from pathlib import Path
import shutil
from datetime import datetime

student_id = "2025-0925"
student_name = "Robert Gabriel A. Gamas"

base_folder = Path(__file__).parent

# file is in SAME folder as script
target_file = base_folder / "intro_2025-0925.txt"

if not target_file.exists():
    print("❌ File not found:", target_file)
    exit()

backup_folder = base_folder / f"backup_{student_id}"
backup_folder.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

backup_filename = f"{target_file.stem}_{student_id}_{timestamp}.txt"
backup_path = backup_folder / backup_filename

shutil.copy2(target_file, backup_path)

log_file = backup_folder / f"backup_log_{student_id}.txt"

with open(log_file, "a", encoding="utf-8") as log:
    log.write("\n=====================\n")
    log.write(f"Student ID: {student_id}\n")
    log.write(f"Student Name: {student_name}\n")
    log.write(f"Original File: {target_file.name}\n")
    log.write(f"Timestamp: {timestamp}\n")
    log.write(f"Backup File: {backup_filename}\n")
    log.write(f"Backup Path: {backup_path}\n")

print(f"\nBackup completed for {student_id} ({student_name})")
print("File saved as:", backup_filename)
print("Log updated at:", log_file)