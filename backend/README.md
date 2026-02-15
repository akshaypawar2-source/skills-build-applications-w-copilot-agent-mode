# OctoFit Tracker - Backend Setup Guide

## Project Structure Created ✓

The following directories and files have been created:

```
backend/
├── requirements.txt          # Python dependencies for Django backend
├── setup.bat                # Setup script for Windows (batch)
└── setup.ps1                # Setup script for Windows (PowerShell)

frontend/
                             # Frontend directory for React.js app
```

## Backend Technology Stack

- **Framework**: Django 4.2.8
- **API**: Django REST Framework 3.14.0
- **Database**: MongoDB with django-mongodb-engine
- **CORS**: django-cors-headers 4.3.1
- **Task Queue**: Celery 5.3.4
- **Cache**: Redis 5.0.1
- **Image Processing**: Pillow 10.1.0
- **Production Server**: Gunicorn 21.2.0

## Setup Steps

### Step 1: Install Python
Python needs to be installed on your system. Download Python 3.11 or later from:
- https://www.python.org/downloads/
- Or use: `winget install Python.Python.3.11`

### Step 2: Create Virtual Environment
After Python is installed, run one of the setup scripts:

**Using PowerShell:**
```powershell
cd backend
.\setup.ps1
```

**Using Command Prompt (Batch):**
```cmd
cd backend
setup.bat
```

**Manual Setup:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Verify Installation
After the setup completes, you should see all packages installed successfully.
Verify with:
```bash
pip list
```

## Next Steps

1. Create Django project structure in the backend
2. Set up MongoDB connection
3. Create models for Users, Activities, Teams, and Leaderboards
4. Create REST API endpoints
5. Set up React.js frontend in the frontend directory
6. Connect frontend to backend API

## Files Description

- `requirements.txt` - Contains all Python package dependencies needed for the OctoFit Tracker backend
- `setup.bat` - Automated setup script for Windows Command Prompt
- `setup.ps1` - Automated setup script for Windows PowerShell

All necessary dependencies are listed and ready to be installed once Python is available.
