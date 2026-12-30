import os
import shutil
from datetime import datetime


# Step 1: disk space in GB
def disk_usage(path):
    usage = shutil.disk_usage(path)
    gb = 1024 * 1024 * 1024
    return usage.total / gb, usage.used / gb, usage.free / gb


# Step 2: size of all files in a folder
def folder_size(path):
    total = 0
    for root, folders, files in os.walk(path):
        for name in files:
            try:
                total = total + os.path.getsize(os.path.join(root, name))
            except OSError:
                pass  # skip files we cannot open
    return total


# Step 3: the n biggest files
def largest_files(path, n):
    result = []
    for root, folders, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                result.append((os.path.getsize(filepath), filepath))
            except OSError:
                pass
    result.sort(reverse=True)
    return result[:n]


# Step 4: bytes to KB, MB, GB
def human_size(num_bytes):
    if num_bytes >= 1024 * 1024 * 1024:
        return f"{num_bytes / (1024 * 1024 * 1024):.1f} GB"
    elif num_bytes >= 1024 * 1024:
        return f"{num_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{num_bytes / 1024:.1f} KB"


# Extra: count files by extension
def count_extensions(path):
    counts = {}
    for root, folders, files in os.walk(path):
        for name in files:
            extension = os.path.splitext(name)[1].lower()
            counts[extension] = counts.get(extension, 0) + 1
    return counts


# Step 7: ask for the folder
folder = input("Folder to scan (press Enter for current): ")
folder = folder.strip().strip('"')  # Windows "Copy as path" adds quotes

if folder == "":
    folder = "."

if not os.path.isdir(folder):
    print("Sorry, that folder does not exist.")
else:
    # Step 5: print the report
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total, used, free = disk_usage(folder)
    size = folder_size(folder)

    print("===== System Health Report =====")
    print("Time:", now)
    print(f"Disk total: {total:.1f} GB")
    print(f"Disk used:  {used:.1f} GB")
    print(f"Disk free:  {free:.1f} GB")
    print("Folder size:", human_size(size))

    print("Top 5 largest files:")
    for file_size, filepath in largest_files(folder, 5):
        print(human_size(file_size), "-", filepath)

    print("Files by extension:")
    for extension, count in count_extensions(folder).items():
        print(extension or "(none)", ":", count)

    # Step 6: add one line to the log file
    free_percent = free / total * 100
    with open("health_log.txt", "a", encoding="utf-8") as log:
        log.write(f"{now} | free disk: {free_percent:.1f}% | folder size: {human_size(size)}\n")
