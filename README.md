# Urban Monitor

Urban Monitor is a computer-vision based urban infrastructure reporting project built to help detect and track public issues such as potholes, broken streetlights, garbage, flooding, and other visible civic problems.

## Purpose

The goal of this project is to make infrastructure complaints faster and easier to handle by:

* accepting uploaded images,
* detecting the issue using a YOLO-based model,
* storing the results,
* and helping route the complaint for review.

## Project Structure

This repository contains:

* `app/` - core application logic
* `frontend/` - user interface files
* `data/uploads/` - uploaded images and related data
* `requirements.txt` - Python dependencies
* `test_script.py` - testing script
* `yolov8n.pt` - YOLO model weight file

## Features

* Image upload support
* AI-based issue detection
* Urban issue classification
* Simple frontend integration
* Local testing support
* Model file included for quick setup

## Tech Stack

* Python
* Streamlit or web frontend components
* YOLOv8
* Computer vision
* File-based upload handling

## How It Works

1. User uploads an image of an urban issue.
2. The backend processes the image.
3. YOLO model detects the object or damage type.
4. The result is shown in the app and can be used for further action.

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application using the project entry point defined in the `app/` folder or the main script used by your setup.

## Notes

This is a temporary README for project explanation and repository understanding. It can be expanded later with:

* installation steps
* API details
* screenshots
* folder-level documentation
* deployment instructions

If you're using **VS Code**, open the integrated terminal and use one command with PowerShell background jobs:

```powershell
Start-Job { uvicorn app.main:app --reload }; streamlit run frontend/app.py
```

Or, if you're using **Git Bash** inside VS Code:

```bash
uvicorn app.main:app --reload & streamlit run frontend/app.py
```

Or, if you're using **Command Prompt (cmd)** in the VS Code terminal:

```cmd
start /B uvicorn app.main:app --reload & streamlit run frontend/app.py
```

