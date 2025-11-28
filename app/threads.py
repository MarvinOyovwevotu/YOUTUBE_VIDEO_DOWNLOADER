import threading
from .downloader import download_video

def start_download_thread(url_entry, folder_path, status_label):
    thread = threading.Thread(
        target=download_video,
        args=(url_entry, folder_path, status_label)
    )
    thread.start()
