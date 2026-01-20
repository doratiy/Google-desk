from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/drive"]
flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
creds = flow.run_local_server(port=0)
service = build("drive", "v3", credentials=creds)



def auth():
    creds = flow.run_local_server(port=0)
    service = build("drive", "v3", credentials=creds)
    return service

if __name__ == '__main__':
    auth()