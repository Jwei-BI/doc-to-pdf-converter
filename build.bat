REM filepath: /f:/coding/doc2pdf/doc-to-pdf-converter/build.bat
@echo off
echo Packaging project into executable...
pyinstaller --onefile --windowed --name doc2pdf --icon=logo.ico --add-data "logo.png;." --add-data "logo.ico;." src/main.py
echo Build complete! Check the "dist" folder.
pause