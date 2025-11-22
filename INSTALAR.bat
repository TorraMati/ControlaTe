@echo off
title ControlaTe - Instalacion
color 0A
cls

echo ========================================
echo   CONTROLATE - INSTALACION
echo ========================================
echo.

REM Instalar pip
echo [1/2] Instalando pip...
if not exist python\Scripts\pip.exe (
    python\python.exe get-pip.py
    echo    Pip instalado!
) else (
    echo    Pip ya esta instalado
)
echo.

REM Instalar dependencias
echo [2/2] Instalando dependencias...
echo    Esto puede tardar algunos minutos...
python\Scripts\pip.exe install -r requirements.txt --quiet
echo.

cls
echo ========================================
echo   INSTALACION COMPLETADA!
echo ========================================
echo.
echo Ahora puedes ejecutar: ABRIR.bat
echo.
pause