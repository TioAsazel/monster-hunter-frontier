# Foca a janela do jogo e envia uma tecla
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
}
"@
$key = $args[0]
if (-not $key) { $key = '{ESC}' }
$p = Get-Process -Name 'mhf-iel-cli' -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $p) { Write-Host 'GAME-NOT-FOUND'; exit 1 }
Write-Host ('HANDLE:{0} TITLE:{1}' -f $p.MainWindowHandle, $p.MainWindowTitle)
[Win]::ShowWindow($p.MainWindowHandle, 9) | Out-Null
Start-Sleep -Milliseconds 500
[Win]::SetForegroundWindow($p.MainWindowHandle) | Out-Null
Start-Sleep -Milliseconds 800
$fg = [Win]::GetForegroundWindow()
Write-Host ('FOREGROUND:{0} MATCH:{1}' -f $fg, ($fg -eq $p.MainWindowHandle))
$w = New-Object -ComObject WScript.Shell
$w.SendKeys($key)
Write-Host ('SENT:{0}' -f $key)
Start-Sleep -Seconds 2
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$scr = [Windows.Forms.Screen]::PrimaryScreen
$bmp = New-Object Drawing.Bitmap $scr.Bounds.Width, $scr.Bounds.Height
$g = [Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($scr.Bounds.Location, [Drawing.Point]::Empty, $scr.Bounds.Size)
$g.Dispose()
$out = 'C:\Users\Charles\AppData\Local\Temp\mhf-tela3.png'
$bmp.Save($out, [Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Host ('SHOT-OK {0}' -f $out)
