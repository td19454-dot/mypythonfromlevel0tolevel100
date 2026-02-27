import os
files = os.listdir("OS FOLDER")
i = 1
for file in files:
    if file.endswith(".txt"):
        print(file)