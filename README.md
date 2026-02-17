# HR Portal - Three-Tier Application

## Architecture
- **Tier 1 (Presentation)**: index.html - Frontend UI
- **Tier 2 (Application)**: app.py + Flask + Gunicorn - Business logic
- **Tier 3 (Data)**: hr.db - SQLite database

## Tech Stack
- Python 3 + Flask (Application Layer)
- SQLite (Database Layer)
- HTML/CSS/JavaScript (Presentation Layer)
- Gunicorn (WSGI Server)
- Nginx (Web Server/Reverse Proxy)

## Deployment Steps on Azure VM

### 1. Upload files to VM
```bash
scp -r hr-app azureuser@YOUR_VM_IP:/home/azureuser/
```

### 2. SSH into VM
```bash
ssh azureuser@YOUR_VM_IP
```

### 3. Setup Application
```bash
cd /home/azureuser/hr-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Configure Nginx
```bash
sudo cp nginx.conf /etc/nginx/sites-available/hr-app
sudo ln -s /etc/nginx/sites-available/hr-app /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx
```

### 5. Start Application
```bash
cd /home/azureuser/hr-app
source venv/bin/activate
nohup gunicorn -w 4 -b 127.0.0.1:5000 app:app > app.log 2>&1 &
```

### 6. Configure Azure NSG
- Go to Azure Portal → VM → Networking
- Add inbound rule: Allow TCP port 80

## Access Application
Open browser: http://YOUR_VM_IP

## Commands Reference

**Check Status:**
```bash
ps aux | grep gunicorn
sudo systemctl status nginx
```

**Stop Application:**
```bash
pkill gunicorn
```

**View Logs:**
```bash
tail -f /home/azureuser/hr-app/app.log
```

## Network Flow
Internet (Port 80) → Nginx (Port 80) → Gunicorn (Port 5000) → Flask App → SQLite DB
