@echo off
echo Cleaning up unnecessary files and directories...

:: Remove frontend build cache
if exist "frontend\.next" (
    echo Removing frontend\.next...
    rmdir /s /q "frontend\.next" 2>nul
)

:: Remove node_modules
if exist "frontend\node_modules" (
    echo Removing frontend\node_modules...
    rmdir /s /q "frontend\node_modules" 2>nul
)

if exist "backend\node_modules" (
    echo Removing backend\node_modules...
    rmdir /s /q "backend\node_modules" 2>nul
)

:: Remove Python cache files
echo Removing Python cache files...
for /d /r %%d in (__pycache__) do @if exist "%%d" rmdir /s /q "%%d" 2>nul
for /r %%f in (*.pyc) do @if exist "%%f" del "%%f" 2>nul
for /r %%f in (*.pyo) do @if exist "%%f" del "%%f" 2>nul

:: Remove various cache and temporary files
if exist "frontend\.next" (
    rmdir /s /q "frontend\.next" 2>nul
)

if exist "backend\__pycache__" (
    rmdir /s /q "backend\__pycache__" 2>nul
)

:: Remove database files that might be temporary
if exist "backend\todo_app.db" (
    del "backend\todo_app.db" 2>nul
)

:: Remove other common temporary files
del "nul" 2>nul

echo Cleanup completed.