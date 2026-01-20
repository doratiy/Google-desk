from auth import auth
import os
from googleapiclient.http import MediaFileUpload


def upload(python_folder_id, name_file, mime_type):
    service = auth()
    names = [name_file]
    ext = [mime_type]
    files = list(zip(names, ext))


    for file_name, mime_type in files:
        if not os.path.exists(file_name):
            print(f"Файл {file_name} не найден локально!")
            continue

        media = MediaFileUpload(
            file_name,
            mimetype=mime_type,
            resumable=True
        )

        file_metadata = {
            'name': file_name,
            'mimeType': mime_type,
            'parents': [python_folder_id]
        }

        r = service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id'
        ).execute()

        file_id = r.get("id")

        print(f"Загружен: {file_name}, ID: {file_id}")
        return file_id
