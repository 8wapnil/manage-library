# Library Management System

A comprehensive CLI-based Library Management System built with **Python** and **MySQL**, featuring a premium **HTML/CSS Project Report**.

## 🚀 Features

- **Book Management**: Add new books, view available titles, and track stock status.
- **Member Management**: Register library members and manage contact details.
- **Issue & Return System**: Handle book issuing and returning with automatic database updates.
- **Interactive Report**: A high-end, designer HTML report/documentation optimized for A4 printing.
- **Relational Database**: Robust schema design using MySQL for data persistence.

## 🛠️ Technology Stack

- **Backend**: Python (CLI)
- **Database**: MySQL
- **Documentation/Report**: HTML5, Tailwind CSS, Javascript
- **Styling**: Google Fonts (Inter, JetBrains Mono)

## 📋 Prerequisites

- Python 3.x
- MySQL Server
- `mysql-connector-python` library

```bash
pip install mysql-connector-python
```

## ⚙️ Setup Instructions

1. **Database Setup**:
   - Open your MySQL terminal.
   - Run the script located at `Code/setup.sql`:
     ```sql
     SOURCE /path/to/project/Code/setup.sql;
     ```

2. **Run the Application**:
   - Execute the Python script:
     ```bash
     python Code/library_system.py
     ```

3. **View the Project Report**:
   - Open `index.html` in any modern web browser to view the premium documentation.

## 📄 Project Structure

- `Code/library_system.py`: Main Python logic.
- `Code/setup.sql`: Database schema initialization.
- `index.html`: Premium project report.
- `style.css`: Custom print-optimized styles.
- `script.js`: Interactive elements and code loader.

---
*Created for AISSCE 2025-26 | Computer Science Project*
