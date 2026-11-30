@echo off
cd /d "C:\Users\kadir.kumas\Desktop\Broker_System"
py -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
pause