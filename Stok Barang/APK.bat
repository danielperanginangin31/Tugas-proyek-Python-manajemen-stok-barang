@echo off
cd /d "%~dp0"
title Manajemen Stok Barang

echo Memeriksa dan memasang kebutuhan aplikasi...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Gagal memasang Flask. Pastikan Python sudah terpasang.
    pause
    exit /b 1
)

echo.
echo Menjalankan server aplikasi...
start "" cmd /c "timeout /t 3 /nobreak >nul & start http://127.0.0.1:5000"
python app.py

pause
