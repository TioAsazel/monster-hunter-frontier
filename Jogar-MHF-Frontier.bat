@echo off
rem MHF Frontier - 1 clique: sobe Postgres + Erupe e abre o cliente.
set "BASE=%~dp0"
set "FRONTIER=%BASE%ferramentas\frontier"
set "PGCTL=%FRONTIER%\pgsql\pgsql\bin\pg_ctl.exe"
set "PGDATA=%FRONTIER%\pgdata"
set "ERUPE=%FRONTIER%\erupe-9.4.1\erupe-ce.exe"
set "ERUPEDIR=%FRONTIER%\erupe-9.4.1"
set "CLIENTDIR=%BASE%MHF-Client"

echo [1/3] Postgres...
"%PGCTL%" -D "%PGDATA%" -l "%PGDATA%\logfile" start >nul 2>&1

echo [2/3] Erupe (portas 53310/53312/54001-54008/8080)...
tasklist /FI "IMAGENAME eq erupe-ce.exe" 2>nul | find /I "erupe-ce.exe" >nul
if errorlevel 1 (
  pushd "%ERUPEDIR%"
  start "Erupe-Frontier" /min "%ERUPE%"
  popd
)
echo Aguardando /health...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ok=$false; for($i=0;$i -lt 30;$i++){ try { $r=Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 http://localhost:8080/health; if($r.StatusCode -eq 200){$ok=$true;break} } catch {}; Start-Sleep -Seconds 2 }; if(-not $ok){ Write-Host 'AVISO: /health nao respondeu. Veja erupe-err.log'; } else { Write-Host 'Servidor OK.' }"

echo [3/3] Cliente sem IE...
if exist "%CLIENTDIR%\mhf-iel-cli.exe" (
  echo Login local hunter/hunter123 + boot direto...
  powershell -NoProfile -ExecutionPolicy Bypass -File "%CLIENTDIR%\Entrar-MHF-Local.ps1"
  exit /b 0
)
if exist "%CLIENTDIR%\MHFLoader.exe" (
  echo Abrindo MHFLoader.exe como admin...
  pushd "%CLIENTDIR%"
  powershell -NoProfile -Command "Start-Process '%CLIENTDIR%\MHFLoader.exe' -Verb RunAs -WorkingDirectory '%CLIENTDIR%'"
  popd
  exit /b 0
)
if exist "%CLIENTDIR%\mhfz.exe" (
  echo Abrindo launcher mhfz.exe...
  start "" "%CLIENTDIR%\mhfz.exe"
  exit /b 0
)
if exist "%CLIENTDIR%\ButterClient\mhfz.exe" (
  echo Abrindo launcher ButterClient\mhfz.exe...
  start "" "%CLIENTDIR%\ButterClient\mhfz.exe"
  exit /b 0
)
if exist "%CLIENTDIR%\mhf.exe" (
  echo Abrindo mhf.exe...
  pushd "%CLIENTDIR%"
  start "" "%CLIENTDIR%\mhf.exe"
  popd
  exit /b 0
)
echo.
echo Cliente NAO encontrado em MHF-Client.
echo Coloque aqui o cliente Frontier (mhf.exe + host.txt) e rode de novo.
echo Abrindo a pasta para voce colar os arquivos...
start "" "%CLIENTDIR%"
pause
exit /b 1
