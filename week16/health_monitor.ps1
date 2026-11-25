$ErrorActionPreference = "Stop"

$folder = ".\week16\evidence"
New-Item -ItemType Directory -Force -Path $folder | Out-Null

$url = "http://127.0.0.1:8091/health"
$results = @()

Write-Host "W16_E14 - BACKEND HEALTH MONITORING"
Write-Host "10 samples, every 2 seconds"
Write-Host ""

for ($i = 1; $i -le 10; $i++) {
    $watch = [System.Diagnostics.Stopwatch]::StartNew()
    $status = 0
    $healthy = $false

    try {
        $response = Invoke-WebRequest `
            -Uri $url `
            -UseBasicParsing `
            -TimeoutSec 3

        $status = [int]$response.StatusCode
        $data = $response.Content | ConvertFrom-Json

        $healthy = ($status -eq 200 -and $data.ok -eq $true)
    }
    catch {
        Write-Host "Sample $i - Connection or response error"
    }

    $watch.Stop()

    $results += [PSCustomObject]@{
        Sample = $i
        Timestamp = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
        HTTP_Status = $status
        Healthy = $healthy
        Response_MS = [math]::Round($watch.Elapsed.TotalMilliseconds, 3)
    }

    Write-Host "Sample $i - HTTP $status - Healthy: $healthy"

    if ($i -lt 10) {
        Start-Sleep -Seconds 2
    }
}

$results | Export-Csv `
    "$folder\W16_E14_Health_Monitoring.csv" `
    -NoTypeInformation

$success = @($results | Where-Object { $_.Healthy }).Count
$failed = $results.Count - $success

$summary = @"
W16_E14 - HEALTH MONITORING RESULTS

Total samples: $($results.Count)
Healthy responses: $success
Failed responses: $failed

Endpoint: GET /health
Environment: Local HTTP
Interval: 2 seconds

Local monitoring only.
Production monitoring has not been established.
"@

$summary | Set-Content `
    "$folder\W16_E14_Health_Summary.txt"

Write-Host ""
Write-Host $summary
