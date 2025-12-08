__Revision 2025-12-08__
A restructuring of the project

Main goals:
+ Start from a given directory path.
    
- Recursively list all `.md` (Markdown) files and subdirectories.
    
- Iterate through all directories to locate every `.md` file.
    
- Parse the content of each Markdown file.
    
- Make all parsed Markdown data accessible for other modules to extract information.

- Utilize SQlite database 

# Why
For my own learning of
+ python
+ datamangement
+ projecting
+ database (SQLite)

# Functionchart, how does it work

## 1 List all .md files
The script is given a file pathway and from it 'Vault.py' first list every subfolder. Then runs though the pathway+subfolder and list every .md file in it.

*As for now, the data I want to extract is locationed in a 'Journal' folder.*

## 2 Open all .md file in the list produced in step 1
Open every .md file and parse it.
It's here other modules/script would be inserted to use the parsed data.

### Example
hen I was on parental leave with my firstborn daughter in 2023, I started diving into the topic of data privacy and personal ownership of information. 

This project was born from that I started using Obsidian as a tool of controlling my own data.

I write weight data into my journal, while Obsidian is good it's missing some features I would like to do with my weight data. Like a graph.
So one goal with this is to extract weight data and present it in a graph.


# Milestone

## Version 0.1
Working listing of all markdown(.md) files
Main script that can open and parse every note given

