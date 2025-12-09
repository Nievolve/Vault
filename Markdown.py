import Vault.Obsidian_Vault as Obsidian_Vault
import Target
import Database
import os


def Init_Parse(Global_Path, Sub_Path, End_Path):
    Year_Folder = []
    Markdown_End_Path = []
    for k in Sub_Path:
        Year_Folder.append(Global_Path+k)
        for j in End_Path:
            Markdown_End_Path.append(k+j)
    for l in Markdown_End_Path:
        try:
            with open(l,'r',encoding='utf-8') as File:
                Loop_File=File.read()
                Markdown_Parse(Loop_File)
        except FileNotFoundError:
            print(f"Filen '{l}' not found")
        except Exception as e:
            print(f"{e} : error")
def Markdown_Parse(markdownList): 
    # Read in function Obs_Vault
    for path,note in markdownList:
        joined = os.path.join(path,note)
        with open(joined,"r", encoding="utf-8") as r:
            print(r.read())
            
    
            
    

def OpenTest():
    with open(r"C:\Users\andre\OneDrive - sti.se\Documents\Project\Vault\Vault\demofile.md") as f:
        print(f.read())



def main():
    Markdown_Parse(Obsidian_Vault.List_Markdown(Target.Windows_11_Path,Obsidian_Vault.List_Subfolder(Target.Windows_11_Path)[2]))


if __name__ == "__main__":
    main()