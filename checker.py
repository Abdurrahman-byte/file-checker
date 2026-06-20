import os 

def check_file_exist():
    filename = input("Enter file name: ")

    if os.path.exists(filename):
        print("file Exists!")
    else:
        print("File not found")


def show_current_folder():
    item = os.getcwd()
    print(f"Current folder: {item}")

def show_files():
    files = os.listdir() 
    print(f"{files}")   

while True:
    print("\n---- File Checker ----")
    print("1. Check File Exist")
    print("2. Show Current Folder")
    print("3. Show Folder")    
    print("4. Quitting program... Goodbye")

    choice = input("Choose option(1-4): ")

    if choice == "1":
        check_file_exist()
    elif choice == "2":
        show_current_folder()
    elif choice == "3":
        show_files()
    elif choice == "4":
        print("Quitting program.... Goodye!")
        break
    else:
        print("Invalid choice! Please choose option(1-4)")

