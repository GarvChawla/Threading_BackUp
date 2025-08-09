import os
import shutil
import threading
import time
from pathlib import Path
from tqdm import tqdm  # For progress bar

# Global variable to track the number of files to be backed up and the current progress
total_files = 0
current_progress = 0
lock = threading.Lock()  # To safely update progress in a multithreaded environment

def count_files(source_folder):
    """
    Recursively count the number of files in the source folder and its subfolders.
    """
    global total_files
    source_folder = Path(source_folder)
    
    for item in source_folder.iterdir():
        if item.is_dir():
            count_files(item)  # Recursively count files in subdirectories
        else:
            total_files += 1

def backup_file(file_path, dest_folder):
    """
    Function to back up a single file from source to destination.
    """
    try:
        # Ensure the destination directory exists
        os.makedirs(dest_folder, exist_ok=True)
        
        # Destination file path
        dest_file = os.path.join(dest_folder, os.path.basename(file_path))
        
        # Copy the file to the destination
        shutil.copy(file_path, dest_file)
        
        # Update the progress bar safely using a lock
        with lock:
            global current_progress
            current_progress += 1
        
        print(f"Backed up: {file_path} -> {dest_file}")
    except Exception as e:
        print(f"Error backing up {file_path}: {e}")

def backup_directory(source_folder, dest_folder):
    """
    Function to back up an entire directory, including nested subfolders.
    """
    global total_files
    source_folder = Path(source_folder)
    dest_folder = Path(dest_folder)
    
    if not source_folder.is_dir():
        print(f"Error: Source folder {source_folder} is not valid.")
        return
    
    # Count all files to backup recursively
    total_files = 0
    count_files(source_folder)
    
    # Create a progress bar to track the backup progress
    with tqdm(total=total_files, desc="Backing up files", unit="file") as pbar:
        threads = []
        
        # Recursively backup files and folders
        for item in source_folder.iterdir():
            dest_item = dest_folder / item.name
            if item.is_dir():
                # If it's a directory, recursively back it up
                threading.Thread(target=backup_directory, args=(item, dest_item)).start()
            else:
                # If it's a file, back it up in a separate thread
                thread = threading.Thread(target=backup_file, args=(item, dest_folder))
                thread.start()
                threads.append(thread)
        
        # Wait for all threads to finish
        for thread in threads:
            thread.join()
        
        # Keep updating the progress bar
        pbar.update(current_progress)

    print("Backup completed!")

if __name__ == "__main__":
    # Set your source and destination folder paths
    source_folder = "D:\Projects\BackUp_Threading\Source"  # Replace with your source folder
    dest_folder = "D:\Projects\BackUp_Threading\Dest"  # Replace with your destination folder
    
    # Start the backup process
    backup_directory(source_folder, dest_folder)
