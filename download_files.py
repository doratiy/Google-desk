from auth import auth
from googleapiclient.http import MediaIoBaseDownload
import io
import os


def download(file_id, name_file):
    os.makedirs("downloaded_files", exist_ok=True)
    service = auth()
    request = service.files().get_media(fileId=file_id)
    fh = io.FileIO(f"downloaded_files/{name_file}", 'wb')
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while done is False:
        status, done = downloader.next_chunk()
        print("Download %d%%." % int(status.progress() * 100))
