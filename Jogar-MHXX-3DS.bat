@echo off
rem MHXX 3DS (base japonesa + update v1.4.0 EN Dasding v5) via Azahar 2126.2.
rem Update .cia ja instalado no perfil Azahar (%APPDATA%\Azahar\sdmc).
set "EMU=%~dp0emuladores\azahar\2126.2\azahar-windows-msvc-2126.2\azahar.exe"
set "ROM=%~dp0isos\Monster Hunter XX - Double Cross (Japan).3ds"
if not exist "%EMU%" goto NOEMU
if not exist "%ROM%" goto NOROM
start "" "%EMU%" "%ROM%"
exit /b 0
:NOEMU
echo Emulador nao encontrado. Reinstale o Azahar em emuladores\azahar\2126.2\
pause
exit /b 1
:NOROM
echo ROM nao encontrada em isos\. Reextraia o zip do MHXX.
pause
exit /b 1
