# Local Testing on Windows

## Prerequisites
- Python 3 installed
- Open Command Prompt or PowerShell

## Steps to Run Locally

### 1. Navigate to project directory
```cmd
cd C:\Users\Clops_Sankalp Arava\Desktop\hr-app
```

### 2. Create virtual environment
```cmd
python -m venv venv
```

### 3. Activate virtual environment
```cmd
venv\Scripts\activate
```

### 4. Install dependencies
```cmd
pip install -r requirements.txt
```

### 5. Run the application
```cmd
python app.py
```

### 6. Access the application
Open browser and go to: http://localhost:5000

## To Stop
Press `Ctrl+C` in the terminal

## Testing Checklist
- [ ] Application loads in browser
- [ ] Can add new employees
- [ ] Employee list displays correctly
- [ ] Can delete employees
- [ ] Data persists after refresh

## Notes
- For local testing, we don't need Nginx
- Flask's built-in server runs on port 5000
- Database file `hr.db` will be created automatically
- Once local testing is successful, proceed to Azure VM deployment
