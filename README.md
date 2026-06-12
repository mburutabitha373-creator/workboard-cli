# WorkBoard CLI Project Management Tool

## 📌 Project Description
This is a Python command-line application that allows users to manage a simple project workflow system. It supports creating users, assigning projects, and managing tasks using a structured CLI interface. All data is stored locally using JSON files.

---

## 🚀 Features

### Users
- Add new users
- List all users

### Projects
- Assign projects to users
- View all projects

### Tasks
- Add tasks to projects
- List tasks under a project
- Mark tasks as completed

---

## ⚙️ Technologies Used
- Python 3
- argparse (CLI handling)
- JSON (data storage)
- File I/O

---

## 📂 Project Structure
workboard-cli/
│
├── main.py
├── data/database.json
├── services/storage.py
├── requirements.txt
└── README.md


---

## ▶️ How to Run the Project

### 1. Activate virtual environment
```bash
source venv/bin/activate
2. Run commands
Add user
python3 main.py add-user --name "Alex" --email "alex@example.com"
Add project
python3 main.py add-project --user "Alex" --title "CLI Tool"
Add task
python3 main.py add-task --project "CLI Tool" --title "Build storage layer"
List tasks
python3 main.py list-tasks --project "CLI Tool"
Complete task
python3 main.py complete-task --project "CLI Tool" --title "Build storage layer"
📦 Installation
pip install -r requirements.txt
workboard-cli/
│
├── main.py
├── data/database.json
├── services/storage.py
├── requirements.txt
└── README.md


---

## ▶️ How to Run the Project

### 1. Activate virtual environment
```bash
source venv/bin/activate
2. Run commands
Add user
python3 main.py add-user --name "Alex" --email "alex@example.com"
Add project
python3 main.py add-project --user "Alex" --title "CLI Tool"
Add task
python3 main.py add-task --project "CLI Tool" --title "Build storage layer"
List tasks
python3 main.py list-tasks --project "CLI Tool"
Complete task
python3 main.py complete-task --project "CLI Tool" --title "Build storage layer"
## Installation
pip install -r requirements.txt
Notes
Data is stored locally in data/database.json
No external database required
Built for learning CLI + Python OOP concepts
👨‍💻 Author
Tabitha Mburu
