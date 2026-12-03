# Student Management Testing

A Flask web application for managing student records, with a pytest suite covering registration, login and logout, sessions, navigation, form validation, file uploads, and browser layout.

## Features

- Register an account and log in or out.
- Add and view student records (name, email, and course).
- Upload student documents in PDF, PNG, JPG, or JPEG format (up to 2 MB).
- Run automated application tests with pytest; responsive UI tests use Selenium and Chrome.

## Requirements

- Python 3
- Google Chrome and a compatible ChromeDriver for the responsive UI tests

## Setup

From the repository root, open a terminal and run:

```powershell
cd StudentManagementTesting
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell prevents virtual environment activation, use the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the application

From the `StudentManagementTesting` directory, start the Flask development server:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). The home page redirects to login. Create an account at `/register` before logging in.

The app initializes its SQLite tables when started. It stores data in `students.db` and uploaded files in `uploads/`, relative to the working directory.

## Run the tests

From the `StudentManagementTesting` directory:

```powershell
python -m pytest
```

The responsive UI tests open Chrome and expect the application to be running at `http://127.0.0.1:5000`. Start the app in another terminal before running the full suite. To run the other tests without that browser check:

```powershell
python -m pytest -k "not responsive"
```
