@echo off
color 0B
echo ==========================================
echo   Building BlueFalcon Windows NetAdapter v9.6
echo ==========================================
echo.

echo Cleaning old builds...
if exist "build" rmdir /s /q "build"

echo Compiling executable...
pyinstaller --clean "BlueFalcon Windows NetAdapter v9.6.spec"

echo.
echo ==========================================
echo   Build Complete!
echo   Executable is located in the \dist\ folder.
echo ==========================================
pause
