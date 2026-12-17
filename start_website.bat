@echo off
cd /d "%~dp0"
echo ============================================================
echo   Starting Smart Industrial Energy AI Web Server...
echo   Once started, open: http://localhost:8000
echo   Keep this window open while using the website.
echo ============================================================
echo.
"C:\Users\Yadnesh Tayade\AppData\Local\Programs\Python\Python313\python.exe" main.py
echo.
echo Server stopped.
pause
