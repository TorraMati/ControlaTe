@echo off
title ControlaTe
color 0B

REM Verificar instalacion
if not exist python\Scripts\streamlit.exe (
    echo.
    echo ERROR: Debes ejecutar INSTALAR.bat primero
    echo.
    pause
    exit /b 1
)

REM Cambiar al directorio
cd /d "%~dp0"

cls
echo ========================================
echo   CONTROLATE
echo ========================================
echo.
echo Iniciando aplicacion...
echo Se abrira automaticamente en tu navegador.
echo.
echo NO CIERRES ESTA VENTANA
echo.
echo ========================================
echo.

REM Ejecutar Streamlit
python\Scripts\streamlit.exe run inicio.py

echo.
echo Aplicacion cerrada.
pause
```

---

## 🧪 Prueba:

1. **Doble clic en `INSTALAR.bat`**
   - Verás instalación de pip
   - Luego instalación de paquetes
   - Puede tardar 3-5 minutos

2. **Doble clic en `ABRIR.bat`**
   - Debería abrir tu navegador
   - ¡App funcionando!

---

## 🐛 Si algo falla:

**Error: "python no es reconocido"**
→ Verifica que la carpeta `python/` tenga `python.exe`

**Error: "streamlit no encontrado"**
→ Ejecuta `INSTALAR.bat` de nuevo

**Error: "pip no funciona"**
→ Verifica el paso 1 (modificar python311._pth)

---

## 📦 Para Distribuir:

Una vez que funcione en tu PC:

1. **Comprimir todo:**
```
   Botón derecho → Enviar a → Carpeta comprimida
```
   Resultado: `ControlaTe.zip` (50-80 MB)

2. **Instrucciones para usuarios:**
```
   1. Descomprimir ControlaTe.zip
   2. Doble clic en INSTALAR.bat (solo primera vez)
   3. Doble clic en ABRIR.bat (siempre)
```

3. **Opcional - Crear README.txt:**
```
   CONTROLATE - INSTALACION Y USO
   
   PRIMERA VEZ:
   1. Descomprimir esta carpeta
   2. Doble clic en INSTALAR.bat
   3. Esperar (3-5 minutos)
   
   USO DIARIO:
   1. Doble clic en ABRIR.bat
   2. NO cerrar ventana negra
   3. ¡Usar la app!