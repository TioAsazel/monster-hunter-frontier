# Extracao do dump MHGU para Recomp - requer prod.keys do SEU Switch.
# Uso: clique-direito > Executar com PowerShell. Original intacto; sem redistribuicao.
$ErrorActionPreference = "Stop"
$Raiz = Split-Path -Parent $MyInvocation.MyCommand.Path
$Sz = "C:\Program Files\7-Zip\7z.exe"
$Hactool = Join-Path $Raiz "ferramentas\hactool\hactool.exe"
$Keys = Join-Path $Raiz "ferramentas\hactool\prod.keys"
$Base1 = Join-Path $Raiz "MONSTER HUNTER GENERATIONS ULTIMATE [0100770008DD8000][v0][Base].part1.rar"
$UpdRar = Join-Path $Raiz "MONSTER HUNTER GENERATIONS ULTIMATE [0100770008DD8800][v262144][1.4.0][UPD].rar"
$Stage = "E:\MHGU-staging"
$Destino = Join-Path $Raiz "emuladores\mhgu-recomp\0.17.9\Windows-MHGURecomp\data"

if (!(Test-Path $Keys)) {
  Write-Host "FALTA prod.keys - coloque o arquivo do SEU Switch em:"
  Write-Host $Keys
  Write-Host "Sem ele o hactool nao abre NSP. Guarde as keys fora do repo."
  pause
  exit 1
}
New-Item -ItemType Directory -Path $Stage -Force | Out-Null
Write-Host "1 de 4 - extraindo Base NSP, demora"
& $Sz x $Base1 -o"$Stage" -y
Write-Host "2 de 4 - extraindo UPD NSP"
& $Sz x $UpdRar -o"$Stage" -y
$BaseNsp = Get-ChildItem $Stage -Filter "*Base*.nsp" | Select-Object -First 1 -ExpandProperty FullName
$UpdNsp = Get-ChildItem $Stage -Filter "*UPD*.nsp" | Select-Object -First 1 -ExpandProperty FullName
Write-Host "Base encontrado"
Write-Host "UPD encontrado"
Write-Host "3 de 4 - hactool base exefs romfs"
& $Hactool -k $Keys -x -t pfs0 "$BaseNsp" --exefsdir="$Stage\base_exefs" --romfsdir="$Stage\base_romfs"
Write-Host "4 de 4 - hactool update romfs"
& $Hactool -k $Keys -x -t pfs0 "$UpdNsp" --romfsdir="$Stage\upd_romfs"
Write-Host "merge base mais update para destino"
Copy-Item "$Stage\base_romfs\*" "$Destino\romfs\" -Recurse -Force
Copy-Item "$Stage\upd_romfs\*" "$Destino\romfs\" -Recurse -Force
Copy-Item "$Stage\base_exefs\*" "$Destino\exefs\" -Recurse -Force
Write-Host "OK. Rode Jogar-MHGU-Recomp.bat para bootar."
pause
