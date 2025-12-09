## Parse folder and subfolder (years) for .md files
# Extract data and make it a desired list.

import Target
import os

def List_Subfolder(path):
    subfolders = []
    for subfolder_in_path in os.listdir(path):
        Subfolder = os.path.join(path, subfolder_in_path)
        if os.path.isdir(Subfolder):
            subfolders.append(Subfolder)
    return subfolders

def List_Markdown(path,folder):
    Year_MarkdownList = []
    yearPath = os.path.join(path, folder)
    for k in os.listdir(yearPath):
        if k.endswith(".md") and os.path.isfile(os.path.join(yearPath, k)):
            Year_MarkdownList.append([yearPath,k])

    return Year_MarkdownList


def main():
    All_Subfolder = List_Subfolder(Target.Windows_11_Path)
    Markdown_2025 = List_Markdown(Target.Windows_11_Path,All_Subfolder[2])
    for path,note in Markdown_2025:
        print(path,note)
if __name__ == "__main__":
    main()