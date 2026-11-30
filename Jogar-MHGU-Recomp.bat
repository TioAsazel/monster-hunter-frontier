@echo off
rem MHGU Recomp (port nativo MHGU Switch 1.4.0, sem emulador).
rem Prefere 0.17.9, cai para 0.17.8 se preciso.
set "BASE=%~dp0emuladores\mhgu-recomp"
set "DIR=%BASE%\0.17.9\Windows-MHGURecomp"
if not exist "%DIR%\mhgurecomp.exe" set "DIR=%BASE%\0.17.8\Windows-MHGURecomp"
if not exist "%DIR%\mhgurecomp.exe" (
  echo Recomp nao encontrado em:
  echo   %DIR%
  pause
  exit /b 1
)
if not exist "%DIR%\data\romfs" (
  echo FALTA O DUMP: copie exefs/+romfs do SEU MHGU 1.4.0 para:
  echo   %DIR%\data\
  echo Ver RECOMP-STAGING.md. Original intacto; sem redistribuicao.
  pause
  exit /b 1
)
start "" "%DIR%\mhgurecomp.exe"
