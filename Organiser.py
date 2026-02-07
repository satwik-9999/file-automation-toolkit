import os
import shutil

# folder to organize (current folder)
path = os.getcwd()

files = os.listdir(path)

# file type → folder mapping
folders = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "PDFs",
    ".txt": "Text",
    ".csv": "CSVs",
    ".docx": "Docs"
}

for file in files:

    # skip python script itself
    if file == "organizer.py":
        continue

    name, ext = os.path.splitext(file)

    if ext in folders:

        folder_name = folders[ext]

        # create folder if not exists
        if not os.path.exists(folder_name):
            os.mkdir(folder_name)

        # move file
        shutil.move(file, os.path.join(folder_name, file))

print("Files organized successfully!")
