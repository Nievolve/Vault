# Parse folder and subfolder (years) for .md files
# Extract data and make it a desired list.

import Target
import os

def Subfolder(path):
    subfolders = []
    for k in os.listdir(path):
        print(k)
        fullPath = os.path.join(path, k)
        # Control for error, make try?
        if os.path.isdir(fullPath):
            subfolders.append(fullPath)
    return subfolders

# Create list of all markdown files inside subfolder
def Markdown(path,subfolder):
    Year_MarkdownList = []
    for yearfolder in subfolder:
        yearPath = os.path.join(path, yearfolder)
        for k in os.listdir(yearPath):
            Year_MarkdownList.append(k)

    return Year_MarkdownList

            


    
 

def main():
    All_Markdown = Markdown(target.Linux_Mint_Path,Subfolder(target.Linux_Mint_Path))
    print(All_Markdown)
if __name__ == "__main__":
    main()