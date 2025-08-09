# Script to generate 100 text files with some sample data
import os

# Define the folder where the files will be created
folder_path = 'D:\Projects\BackUp_Threading\Source\Sub'
os.makedirs(folder_path, exist_ok=True)

# Generate 100 text files with some sample data
for i in range(1, 101):
    file_path = os.path.join(folder_path, f"file{i}.txt")
    with open(file_path, 'w') as file:
        file.write(f"This is a sample text for file {i}. This file is generated for testing purposes.\n")
        file.write(f"Additional data line for file {i}.\n")
        file.write("End of the sample file.\n")

# Return the folder path where the files are stored
folder_path
