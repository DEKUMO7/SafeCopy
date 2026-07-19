# 🛡️ SafeCopy

SafeCopy is a Windows desktop application built with Python and Tkinter. It creates a copy of the selected file, opens the copied version, and keeps the original file unchanged.

## ✨ Features

- Supports all file types
- Creates a new copy with a unique name (e.g., File (2).txt)
- Opens the copied file automatically
- Prevents overwriting existing copies
- Simple and easy-to-use interface

## 📋 Requirements

- Python 3.10 or later
- Windows OS

## 📦 Installation

1. Clone the repository:

git clone https://github.com/DEKUMO7/SafeCopy.git
2. Open the project folder:

cd SafeCopy
3. (Optional) Create a virtual environment:

python -m venv venv
4. Activate the virtual environment:

Windows

venv\Scripts\activate
5. Install the required packages:

pip install pyinstaller
## ▶️ Running the Project

Run the application using:

python main.py
## 🏗️ Build the Windows Application

To create a standalone executable:

pyinstaller --onefile --windowed --icon=icon.ico main.py
The executable will be available in the dist folder.

## 📁 Project Structure

SafeCopy/
│── main.py
│── icon.ico
│── README.md
│── dist/
└── build/
## 🤝 Contributing

Feel free to fork the repository, improve the project, and submit a pull request.

## 👨‍💻 Author

Debangshu Kumar Mondal