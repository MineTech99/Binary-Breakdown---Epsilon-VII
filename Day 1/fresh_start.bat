@echo off
setlocal

if not exist "%~dp0Restart\buggy_auth.py" (
    echo ERROR: Restart\buggy_auth.py was not found.
    exit /b 1
)
if not exist "%~dp0Restart\users.csv" (
    echo ERROR: Restart\users.csv was not found.
    exit /b 1
)

copy /Y "%~dp0Restart\buggy_auth.py" "%~dp0buggy_auth.py" >nul
if errorlevel 1 (
    echo ERROR: Could not copy buggy_auth.py.
    exit /b 1
)

copy /Y "%~dp0Restart\users.csv" "%~dp0users.csv" >nul
if errorlevel 1 (
    echo ERROR: Could not copy users.csv.
    exit /b 1
)

echo Fresh start files restored successfully.
exit /b 0
