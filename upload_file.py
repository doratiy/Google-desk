from googleapiclient.http import MediaFileUpload


def upload(python_folder_id, name_file, mime_type, service):
        media = MediaFileUpload(
            name_file,
            mimetype=mime_type,
            resumable=True
        )

        file_metadata = {
            'name': name_file,
            'mimeType': mime_type,
            'parents': [python_folder_id]
        }

        r = service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id'
        ).execute()

        file_id = r.get("id")
        return file_id
