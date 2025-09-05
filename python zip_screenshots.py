import os
import zipfile
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive

# 🔹 Change this path to your screenshots folder
screenshots_folder = r"C:\Users\YourName\Desktop\Module12_Screenshots"

# 🔹 Output zip file name
zip_filename = "Module12_PostgreSQL_Python_Practicals.zip"

def create_zip_with_renaming(folder_path, zip_name):
    files = sorted(os.listdir(folder_path))  # sort to maintain order
    with zipfile.ZipFile(zip_name, 'w') as zipf:
        for i, file in enumerate(files, start=1):
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                new_name = f"{i:02d}_{file}"  # rename in sequence
                full_path = os.path.join(folder_path, file)
                zipf.write(full_path, arcname=new_name)
                print(f"Added: {new_name}")
    print(f"\n✅ Zip created successfully: {zip_name}")

def upload_to_drive(file_path):
    # Authenticate Google Drive
    gauth = GoogleAuth()
    gauth.LocalWebserverAuth()  # opens browser for login
    drive = GoogleDrive(gauth)

    # Upload file
    file = drive.CreateFile({'title': os.path.basename(file_path)})
    file.SetContentFile(file_path)
    file.Upload()
    file.InsertPermission({'type': 'anyone', 'value': 'anyone', 'role': 'reader'})

    print(f"✅ Uploaded to Google Drive: {file['title']}")
    print(f"🔗 Shareable Link: {file['alternateLink']}")

# Run process
create_zip_with_renaming(screenshots_folder, zip_filename)
upload_to_drive(zip_filename)
