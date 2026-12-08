@echo off
setlocal
cd /d "%~dp0"
if errorlevel 1 exit /b 1

where py >nul 2>nul
if errorlevel 1 goto use_python
set "PYTHON_CMD=py -3"
goto create_venv

:use_python
where python >nul 2>nul
if errorlevel 1 goto python_not_found
set "PYTHON_CMD=python"

:create_venv
if not exist ".venv\Scripts\python.exe" (
    %PYTHON_CMD% -m venv .venv
    if errorlevel 1 exit /b 1
)

".venv\Scripts\python.exe" -m pip install -r "src\requirements.txt"
if errorlevel 1 exit /b 1

".venv\Scripts\python.exe" "src\main.py" %*
exit /b %errorlevel%

:python_not_found
echo Python 3.10 or newer was not found. Install Python and try again.
exit /b 1
