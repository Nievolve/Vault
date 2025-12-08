import Vault
import Target
import Database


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
def Markdown_Parse(Markdown_File): # Read in list
    pass
    
            
    

    




def main():
    pass

if __name__ == "__main__":
    main()