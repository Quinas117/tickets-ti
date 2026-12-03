@echo off
py -m pip install -r requirements.txt
py -m PyInstaller --noconsole --onefile --name TicketsTI --add-data "ui;ui" app.py
echo.
echo Pronto: dist\TicketsTI.exe
pause
