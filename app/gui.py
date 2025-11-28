import tkinter as tk
from tkinter import filedialog, messagebox
from .downloader import download_video
from .threads import start_download_thread

folder_path = None
url_entry = None
status_label = None

def choose_folder():
    folder = filedialog.askdirectory()
    folder_path.set(folder)

def launch_gui():
    global folder_path, url_entry, status_label

    root = tk.Tk()
    root.title("YouTube Downloader")
    root.geometry("450x250")
    root.resizable(False, False)

    folder_path = tk.StringVar()

    title = tk.Label(root, text="YouTube Video Downloader", font=("Arial", 16, "bold"))
    title.pack(pady=10)

    url_label = tk.Label(root, text="Enter YouTube URL:")
    url_label.pack()

    url_entry = tk.Entry(root, width=50)
    url_entry.pack(pady=5)

    folder_btn = tk.Button(root, text="Choose Folder", command=choose_folder)
    folder_btn.pack()

    folder_display = tk.Label(root, textvariable=folder_path, fg="gray")
    folder_display.pack(pady=3)

    download_btn = tk.Button(root, text="Download Video", bg="red", fg="white",
                             command=lambda: start_download_thread(url_entry, folder_path, status_label))
    download_btn.pack(pady=10)

    status_label = tk.Label(root, text="", font=("Arial", 12))
    status_label.pack()

    root.mainloop()
