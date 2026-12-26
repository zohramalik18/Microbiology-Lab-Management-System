# Microbiology Lab Management System — CIT Beginner Version

## About
A simple educational project using Python and Streamlit. It demonstrates beginner topics:
conditions, loops, functions, modules, lists, list methods, tuples, dictionaries, sets,
error handling, a linear-search algorithm, and a small recursion example.

## Features
- Add sample records
- View and search records
- Update a sample's status
- Delete a sample
- Dashboard counts by status and sample type
- Streamlit user interface

## Requirements
- Python 3.10 or newer
- pip
- Internet connection to install Streamlit

## Project structure

```text
microbiology_lab_management_CIT/
|
|-- app.py
|-- lab_logic.py
|-- requirements.txt
|-- README.md
```

## Windows setup (VS Code terminal / PowerShell)

Open the terminal inside this folder and run:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell does not allow activation, use Command Prompt:

```cmd
py -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Streamlit normally opens the project at http://localhost:8501.

## Important storage note
This version does not use SQL, SQLite, or a database because those topics have not yet
been covered in the course. Records are held in Streamlit session memory. They are
available while the app session is active, but may be lost when the session ends or
the server restarts.

## Stop the app
Press Ctrl+C in the terminal. To exit the virtual environment, type:

```bash
deactivate
```
