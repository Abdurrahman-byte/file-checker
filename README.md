# 📁 File Checker Utility

A simple command-line Python application that helps users interact with the file system by checking whether files exist, displaying the current working directory, and listing files in a folder.

---

## 📌 Overview

The File Checker Utility is a beginner-friendly Python project designed to demonstrate how to work with the operating system using Python's built-in `os` module.

The application provides a menu-driven interface that allows users to:

* Check if a file exists
* View the current working directory
* Display files and folders in the current directory

---

## ✨ Features

* 🔍 Check if a file exists
* 📂 Display the current working directory
* 📋 List all files and folders in the current directory
* 🔄 Menu-driven interface
* 🚪 Graceful program exit

---

## 🛠️ Technologies Used

* Python 3
* OS Module (`os`)
* File System Operations
* Loops and Conditional Statements

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/file-checker-utility.git
```

2. Navigate to the project folder

```bash
cd file-checker-utility
```

3. Run the application

```bash
python main.py
```



🎮 Usage

When the program starts, you'll see the following menu:

```text
---- File Checker ----
1. Check File Exist
2. Show Current Folder
3. Show Folder
4. Quit
```

 Menu Options

1. Check File Exist

Enter a file name to verify whether it exists in the current directory.

Example:

```text
Enter file name: notes.txt
File Exists!
```

2. Show Current Folder

Displays the current working directory.

Example:

```text
Current folder: C:\Users\Username\Projects
```

 3. Show Folder

Lists all files and folders in the current directory.

Example:

```text
['main.py', 'README.md', 'data.txt']
```

4. Quit

Exits the program.



📂 Project Structure

```text
file-checker-utility/
│
├── main.py
└── README.md
```



🧠 Concepts Practiced

This project helped reinforce:

* Working with the `os` module
* File and directory management
* User input handling
* Menu-driven program design
* Loops and conditional logic
* Basic automation concepts



🔮 Future Improvements

* 📄 Display file size information
* 📅 Show file creation and modification dates
* 🗑️ Delete selected files
* 📂 Browse specific directories
* 🔍 Search for files by extension
* 📊 Display file statistics
* 🖥️ Build a graphical user interface (GUI)



 ⚠️ Known Limitations

* Searches only within the current working directory
* No advanced file filtering options
* No support for nested directory navigation



 👨‍💻 Author

Abdurrahman

Python Developer | AI/ML Enthusiast



 ⭐ Project Goal

This project was built to practice Python file system operations and gain experience working with directories and files through the `os` module.
