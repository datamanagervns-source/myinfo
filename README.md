# MyInfo

A small Windows app that shows your user name, computer name,
Windows version, RAM, free disk space and IP address.

## Run
python myinfo.py

## Build the .exe
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name MyInfo myinfo.py
