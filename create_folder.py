from auth import auth


def create_folder(name_main_folder, name_files_folder):
    service = auth()
    file_metadata = {
        'name': name_main_folder,
        'mimeType': 'application/vnd.google-apps.folder',
    }
    project_folder = service.files().create(body=file_metadata, fields="id").execute()
    project_folder_id = project_folder.get("id")

    file_metadata = {
        'name': name_files_folder,
        'mimeType': 'application/vnd.google-apps.folder',
        'parents': [project_folder_id]
    }
    python_folder = service.files().create(body=file_metadata, fields="id").execute()
    python_folder_id = python_folder.get("id")
    return python_folder_id
