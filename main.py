from create_folder import create_folder
from upload_file import upload
from download_files import download
from  get_sharing_link import get_links
from auth import auth
import argparse


def main(name_main_folder, name_files_folder, name_file, mime_type):
    service = auth()
    python_folder_id = create_folder(name_main_folder,  name_files_folder, service)
    file_id = upload(python_folder_id, name_file, mime_type, service)
    download(file_id, name_file, service)
    link = get_links(file_id, service)
    print(f"ссылка на файл: {link.get('webViewLink')}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="загрузка файлов на диск")
    parser.add_argument(
    "-nmf",
                        "--name_main_folder",
                        help="Введите имя корневой папки",
                        required=False,
                        default="Projects"
    )
    parser.add_argument(
    "-nf",
                        "--name_files_folder",
                        help="Введите имя папки для файлов",
                        required=False,
                        default="files"
    )
    parser.add_argument(
    "-n",
                        "--name_file",
                        help="Введите имя файла для загрузки",
                        required=True
    )
    parser.add_argument(
    "-mt",
                        "--mime_type",
                        help="Введите MIME type для загружаемого файла",
                        required=True
    )

    args = parser.parse_args()
    main(
            args.name_main_folder,
            args.name_files_folder,
            args.name_file,
            args.mime_type
    )
