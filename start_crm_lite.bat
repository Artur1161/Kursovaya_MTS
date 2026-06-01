@echo off
setlocal
cd /d "%~dp0"

if /I "%~1"=="--check" goto check

call :resolve_python
if errorlevel 1 goto missing_python

%PYTHON_CMD% -c "import openpyxl" >nul 2>nul
if errorlevel 1 (
    echo Installing required package: openpyxl
    %PYTHON_CMD% -m pip install --disable-pip-version-check -r requirements.txt
    if errorlevel 1 (
        echo Failed to install required packages.
        echo Run this command manually:
        echo %PYTHON_CMD% -m pip install -r requirements.txt
        pause
        exit /b 1
    )
)

%PYTHON_CMD% -X utf8 run_app.py
exit /b %errorlevel%

:missing_python
echo Python 3 was not found.
echo Install Python 3 and run this file again.
pause
exit /b 1

:check
call :resolve_python
if not errorlevel 1 (
    echo %PYTHON_CMD%
    exit /b 0
)

echo missing
exit /b 1

:resolve_python
where py >nul 2>nul
if not errorlevel 1 (
    set "PYTHON_CMD=py -3"
    exit /b 0
)

where python >nul 2>nul
if not errorlevel 1 (
    set "PYTHON_CMD=python"
    exit /b 0
)

exit /b 1
