$ErrorActionPreference = "Stop"

$root = (Get-Location).Path
$evidence = Join-Path $root "week16\evidence"

# Find the actual backend listening on port 8091
$listener = Get-NetTCPConnection -LocalPort 8091 -State Listen |
    Select-Object -First 1

if (-not $listener) {
    throw "Backend is not listening on port 8091."
}

$backendPid = [int]$listener.OwningProcess
$backend = Get-CimInstance Win32_Process -Filter "ProcessId=$backendPid"

if ($backend.CommandLine -notmatch "server\.py") {
    throw "Port 8091 is not owned by server.py."
}

Write-Host "W16_E07 - CORRECTED RESOURCE MONITORING" -ForegroundColor Cyan
Write-Host "Backend PID: $backendPid"
Write-Host "Backend: $($backend.CommandLine)"

# Preserve previous evidence
$old = Join-Path $evidence "W16_E07_Resource_Samples.csv"
if (Test-Path $old) {
    Copy-Item $old (Join-Path $evidence "W16_E07_Previous_Unverified_Samples.csv") -Force
}

foreach ($name in @("W16_E06_Peak_Results.csv", "W16_E06_Peak_Summary.txt")) {
    $source = Join-Path $evidence $name
    if (Test-Path $source) {
        Copy-Item $source (Join-Path $evidence ("Original_" + $name)) -Force
    }
}

$stdout = Join-Path $evidence "W16_E07_Peak_Run_Log.txt"
$stderr = Join-Path $evidence "W16_E07_Peak_Error_Log.txt"

$previousCpu = (Get-Process -Id $backendPid).CPU
$previousTime = Get-Date
$cores = [Environment]::ProcessorCount

Write-Host "Starting 300-request workload..."

$load = Start-Process `
    -FilePath (Get-Command python).Source `
    -ArgumentList "week16\peak_performance.py" `
    -WorkingDirectory $root `
    -RedirectStandardOutput $stdout `
    -RedirectStandardError $stderr `
    -PassThru

$samples = @()

do {
    Start-Sleep -Milliseconds 500

    $process = Get-Process -Id $backendPid -ErrorAction Stop
    $now = Get-Date

    $seconds = ($now - $previousTime).TotalSeconds
    $cpuDelta = $process.CPU - $previousCpu

    $samples += [PSCustomObject]@{
        Time = $now.ToString("HH:mm:ss.fff")
        CPU_Percent = [math]::Round(
            [math]::Max(0, ($cpuDelta / $seconds / $cores) * 100), 3
        )
        Memory_MB = [math]::Round($process.WorkingSet64 / 1MB, 2)
    }

    $previousCpu = $process.CPU
    $previousTime = $now

    $load.Refresh()
} while (-not $load.HasExited)

$load.WaitForExit()

$samples | Export-Csv `
    (Join-Path $evidence "W16_E07_Resource_Samples.csv") `
    -NoTypeInformation

$log = Get-Content $stdout -Raw

if (
    $log -notmatch "Total requests:\s*300" -or
    $log -notmatch "Successful requests:\s*300" -or
    $log -notmatch "Failed requests:\s*0"
) {
    Get-Content $stdout
    Get-Content $stderr
    throw "Repeated workload did not meet the expected 300/300 result."
}

$cpu = $samples | Measure-Object CPU_Percent -Average -Maximum
$memory = $samples | Measure-Object Memory_MB -Average -Maximum

$summary = @"
W16_E07 - VERIFIED CPU AND MEMORY RESULTS

Actual backend PID: $backendPid
CPU cores: $cores
Samples collected: $($samples.Count)

Average CPU: $([math]::Round($cpu.Average,3))%
Peak CPU: $([math]::Round($cpu.Maximum,3))%

Average memory: $([math]::Round($memory.Average,2)) MB
Peak memory: $([math]::Round($memory.Maximum,2)) MB

Repeated workload: 300/300 successful
Endpoint: GET /health
Environment: Local HTTP
"@

$summary | Set-Content (Join-Path $evidence "W16_E07_Resource_Summary.txt")

Write-Host $summary -ForegroundColor Green
