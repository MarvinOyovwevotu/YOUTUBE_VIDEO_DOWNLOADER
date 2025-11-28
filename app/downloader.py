import os
from yt_dlp import YoutubeDL
from tkinter import messagebox

def download_video(url_entry, folder_path, status_label):
    try:
        url = url_entry.get()
        if url == "":
            messagebox.showerror("Error", "Bro enter a YouTube URL now 😭")
            return
        
        folder = folder_path.get()
        if folder == "":
            messagebox.showerror("Error", "Select a folder first 😒")
            return
        
        status_label.config(text="Downloading...", fg="blue")

        # Use yt-dlp instead of pytube (more reliable with YouTube's current security)
        ydl_opts = {
            'format': 'best[ext=mp4]',  # Get best quality MP4
            'outtmpl': os.path.join(folder, '%(title)s.%(ext)s'),
            'quiet': False,
            'no_warnings': False,
        }
        
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
        
        status_label.config(text=f"Download complete 🎉", fg="green")
        messagebox.showinfo("Success", f"Video saved:\n{filename}")
    except Exception as e:
        status_label.config(text="Download failed 💀", fg="red")
        error_msg = str(e)
        # Provide helpful hints for common errors
        if "400" in error_msg or "Bad Request" in error_msg:
            error_msg += "\n\nTip: YouTube may be blocking requests. Try:\n1. Update yt-dlp: pip install --upgrade yt-dlp\n2. Use a different URL\n3. Wait a few minutes and retry"
        elif "404" in error_msg or "not found" in error_msg.lower():
            error_msg += "\n\nTip: The video may not exist or is unavailable."
        messagebox.showerror("Error", f"Download failed:\n{error_msg}")
