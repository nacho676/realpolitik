# Acompana la medicion: anota la memoria del juego cada 5 segundos y, al cerrarlo, guarda los registros antes de que se borren.
# Se deja abierto durante todas las partidas; sirve para varias seguidas. Se corta cerrando la ventana.
# Uso: powershell -ExecutionPolicy Bypass -File herramientas\medir_rendimiento.ps1
$ErrorActionPreference = 'Stop'
$user = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$logs = Join-Path $user 'logs'
$save = Join-Path $user 'rendimiento_realpolitik'
$inv = [Globalization.CultureInfo]::InvariantCulture
$os = Get-CimInstance Win32_OperatingSystem
$gpu = (Get-CimInstance Win32_VideoController | ForEach-Object { $_.Name }) -join ' + '
$cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1).Name
$pc = "$cpu; $gpu; $([math]::Round($os.TotalVisibleMemorySize / 1MB)) GB"
Write-Host "Equipo: $pc"

while ($true) {
    Write-Host 'Esperando a que se abra el juego (hoi4.exe)...'
    while (-not ($p = Get-Process hoi4 -ErrorAction SilentlyContinue | Select-Object -First 1)) { Start-Sleep 3 }
    $dir = Join-Path $save (Get-Date -Format 'yyyyMMdd_HHmmss')
    New-Item -ItemType Directory -Force $dir | Out-Null
    $csv = Join-Path $dir 'memoria.csv'
    'hora,memoria_mb,reservada_mb,video_mb,libre_mb' | Out-File $csv -Encoding ascii
    Write-Host "Juego abierto. Guardando en $dir"
    $done = $false; $n = 0; $video = 0
    while (-not $p.HasExited) {
        $p.Refresh()
        if ($n % 6 -eq 0) {
            $free = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1KB
            try { $video = (Get-CimInstance Win32_PerfFormattedData_GPUPerformanceCounters_GPUProcessMemory -Filter "Name like 'pid_$($p.Id)_%'" | ForEach-Object { $_.DedicatedUsage + $_.SharedUsage } | Measure-Object -Sum).Sum / 1MB } catch { $video = 0 }
        }
        $line = [string]::Format($inv, '{0},{1:0},{2:0},{3:0},{4:0}', (Get-Date -Format 'HH:mm:ss'), ($p.WorkingSet64 / 1MB), ($p.PrivateMemorySize64 / 1MB), $video, $free)
        $line | Out-File $csv -Append -Encoding ascii
        if (-not $done -and $n % 6 -eq 0) {
            $tail = Get-Content (Join-Path $logs 'game.log') -Tail 1500 -ErrorAction SilentlyContinue
            if ($tail -match 'MDR PERF FIN') { $done = $true; Write-Host 'MEDICION TERMINADA: ya se puede cerrar el juego.' -ForegroundColor Green; 1..3 | ForEach-Object { [console]::Beep(880, 400) } }
        }
        $n++; Start-Sleep 5
    }
    Start-Sleep 2
    foreach ($f in 'game.log', 'error.log', 'system.log') { Copy-Item (Join-Path $logs $f) $dir -ErrorAction SilentlyContinue }
    Copy-Item (Join-Path $user 'settings.txt') (Join-Path $dir 'settings_juego.txt') -ErrorAction SilentlyContinue
    Copy-Item (Join-Path $PSScriptRoot '..\SETTINGS.txt') (Join-Path $dir 'settings_realpolitik.txt') -ErrorAction SilentlyContinue
    Copy-Item (Join-Path $user 'mod\Realpolitik_Rendimiento\sistemas.json') $dir -ErrorAction SilentlyContinue
    $pc | Out-File (Join-Path $dir 'equipo.txt') -Encoding utf8
    Write-Host "Registros guardados en $dir"
}
