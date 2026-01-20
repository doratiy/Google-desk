from auth import auth


def get_links(file_id):
    service = auth()
    params = {
        "role": "Writer",
        "type": "anyone"
    }

    service.permissions().create(fileId=file_id,body = params).execute()
    return service.files().get(fileId=file_id, fields = 'webViewLink').execute()
