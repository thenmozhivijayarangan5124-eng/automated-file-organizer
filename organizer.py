import os
import shutil

# Ask the user to enter the folder path
folder_path = input("Enter the folder path to organize: ")

# Dictionary containing file categories and their extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Python Files": [".py"]
}

# Check whether the folder exists
if not os.path.exists(folder_path):
    print("Folder not found!")
    exit()

# Read all files in the folder
for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    # Process only files (ignore folders)
    if os.path.isfile(file_path):

        # Get the file extension
        extension = os.path.splitext(file)[1].lower()

        moved = False

        # Check which category the file belongs to
        for folder, extensions in file_types.items():

            if extension in extensions:

                destination = os.path.join(folder_path, folder)

                # Create destination folder if it does not exist
                os.makedirs(destination, exist_ok=True)

                # Move the file
                shutil.move(file_path, os.path.join(destination, file))

                print(f"Moved: {file} -> {folder}")

                moved = True
                break

        # Move unknown file types into Others
        if not moved:

            other_folder = os.path.join(folder_path, "Others")

            os.makedirs(other_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(other_folder, file))

            print(f"Moved: {file} -> Others")

print("\nFile organization completed successfully!")