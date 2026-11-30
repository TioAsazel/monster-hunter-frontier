# Envia teclas via SendInput (scancode, funciona em jogos DirectInput) + screenshot
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [StructLayout(LayoutKind.Sequential)] public struct INPUT {
    public uint type; public ushort wVk; public ushort wScan;
    public uint dwFlags; public uint time; public IntPtr dwExtraInfo;
  }
  [DllImport("user32.dll")] public static extern uint SendInput(uint n, INPUT[] p, int cb);
  public static void Key(ushort scan, bool up) {
    INPUT[] inp = new INPUT[1];
    inp[0].type = 1; inp[0].wVk = 0; inp[0].wScan = scan;
    inp[0].dwFlags = (uint)(0x0008 | (up ? 0x0002 : 0));
    inp[0].time = 0; inp[0].dwExtraInfo = IntPtr.Zero;
    SendInput(1, inp, Marshal.SizeOf(typeof(INPUT)));
  }
}
"@
# mapa: ESC=01 ENTER=1C UP=48 DOWN=50 LEFT=4B RIGHT=4D
$seq = $args[0]
if (-not $seq) { $seq = 'ESC' }
$map = @{ ESC=0x01; ENTER=0x1C; UP=0x48; DOWN=0x50; LEFT=0x4B; RIGHT=0x4D }
$p = Get-Process -Name 'mhf-iel-cli' -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $p) { Write-Host 'GAME-NOT-FOUND'; exit 1 }
[Win]::ShowWindow($p.MainWindowHandle, 9) | Out-Null
Start-Sleep -Milliseconds 400
[Win]::SetForegroundWindow($p.MainWindowHandle) | Out-Null
Start-Sleep -Milliseconds 800
foreach ($k in ($seq -split ',')) {
  $k = $k.Trim()
  if ($k -match '^WAIT(\d+)$') { Start-Sleep -Milliseconds ([int]$Matches[1]); continue }
  if ($k -match '^X([0-9A-Fa-f]{2})$') { $sc = [Convert]::ToUInt16($Matches[1], 16) }
  else { $sc = $map[$k] }
  if ($null -eq $sc) { Write-Host ('KEY-DESCONHECIDA:{0}' -f $k); continue }
  [Win]::Key($sc, $false)
  Start-Sleep -Milliseconds 120
  [Win]::Key($sc, $true)
  Start-Sleep -Milliseconds 400
  Write-Host ('SENT:{0}' -f $k)
}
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
