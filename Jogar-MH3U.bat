@echo off
rem MH3U Europe (Jhen + Ceadeus + Dire Miralis) via Azahar 2126.2.
set "EMU=%~dp0emuladores\azahar\2126.2\azahar-windows-msvc-2126.2\azahar.exe"
set "ROM=%~dp0isos\Monster Hunter 3 Ultimate (Europe) (En,Fr,De,Es,It).3ds"
if not exist "%EMU%" goto NOEMU
if not exist "%ROM%" goto NOROM
start "" "%EMU%" "%ROM%"
exit /b 0
:NOEMU
echo Emulador nao encontrado. Reinstale o Azahar em emuladores\azahar\2126.2\
pause
exit /b 1
:NOROM
echo ROM nao encontrada em isos\. Reextraia o 7z do MH3U.
pause
exit /b 1
