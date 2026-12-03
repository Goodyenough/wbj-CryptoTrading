param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("daily", "paper_4h")]
    [string]$Mode
)

$ErrorActionPreference = "Stop"
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[Console]::InputEncoding = $utf8NoBom
[Console]::OutputEncoding = $utf8NoBom
$OutputEncoding = $utf8NoBom
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$python = Join-Path $projectRoot ".venv\Scripts\python.exe"
$logDir = Join-Path $projectRoot "logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

if ($Mode -eq "daily") {
    $logPath = Join-Path $logDir "daily_paper_update.log"
    $label = "daily paper update"
    $commandArgs = @("main.py", "daily", "--account", "demo", "--no-obsidian")
    $successSteps = @("scan done", "add-from-scan done", "paper update done", "paper report done", "observation-dashboard done")
} else {
    $logPath = Join-Path $logDir "paper_4h_update.log"
    $label = "paper 4h update"
    $commandArgs = @("main.py", "paper", "cycle", "--run-type", "paper_4h_update", "--account", "demo", "--no-obsidian")
    $successSteps = @("paper update done", "paper report done", "observation-dashboard done")
}

if (Test-Path -LiteralPath $logPath) {
    $bytes = [System.IO.File]::ReadAllBytes($logPath)
    $isUtf16 = $bytes.Length -ge 2 -and (
        ($bytes[0] -eq 0xFF -and $bytes[1] -eq 0xFE) -or
        ($bytes[0] -eq 0xFE -and $bytes[1] -eq 0xFF)
    )
    if ($isUtf16) {
        $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
        $archivePath = Join-Path $logDir "$([System.IO.Path]::GetFileNameWithoutExtension($logPath)).legacy_utf16_$timestamp.log"
        Move-Item -LiteralPath $logPath -Destination $archivePath
    }
}

function Write-LogLine([string]$Message) {
    Add-Content -LiteralPath $logPath -Value $Message -Encoding UTF8
}

trap {
    $message = $_.Exception.Message
    if ([string]::IsNullOrWhiteSpace($message)) {
        $message = $_.ToString()
    }
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] === $label failed powershell_exception: $message ==="
    exit 1
}

function Get-NotifyWebhookUrl {
    $candidateNames = @(
        "CRYPTO_TRADING_WECOM_WEBHOOK_URL",
        "WECHAT_WORK_WEBHOOK_URL",
        "WECOM_WEBHOOK_URL",
        "QYWX_WEBHOOK_URL"
    )
    foreach ($name in $candidateNames) {
        $value = [Environment]::GetEnvironmentVariable($name, "Process")
        if ([string]::IsNullOrWhiteSpace($value)) {
            $value = [Environment]::GetEnvironmentVariable($name, "User")
        }
        if ([string]::IsNullOrWhiteSpace($value)) {
            $value = [Environment]::GetEnvironmentVariable($name, "Machine")
        }
        if (-not [string]::IsNullOrWhiteSpace($value)) {
            return $value.Trim()
        }
    }
    return $null
}

function Get-RunIdFromOutput([string[]]$OutputLines) {
    foreach ($line in $OutputLines) {
        if ($line -match "^run_id=(.+)$") {
            return $Matches[1].Trim()
        }
    }
    return $null
}

function Get-DatabaseRunDetail([string]$RunId) {
    if ([string]::IsNullOrWhiteSpace($RunId)) {
        return "database: run_id not found in task output"
    }
    $code = @"
import sqlite3
import sys

db_path, run_id = sys.argv[1], sys.argv[2]
con = sqlite3.connect(db_path)
con.row_factory = sqlite3.Row
run = con.execute(
    "SELECT run_id, run_type, status, started_at, finished_at, error_message FROM runs WHERE run_id = ?",
    (run_id,),
).fetchone()
if run is None:
    print(f"database: run_id={run_id} not found")
else:
    snapshots = con.execute("SELECT COUNT(*) FROM paper_snapshots WHERE run_id = ?", (run_id,)).fetchone()[0]
    events = con.execute("SELECT COUNT(*) FROM paper_events WHERE run_id = ?", (run_id,)).fetchone()[0]
    print(
        "database: "
        f"run_id={run['run_id']} "
        f"run_type={run['run_type']} "
        f"status={run['status']} "
        f"snapshots={snapshots} "
        f"events={events}"
    )
"@
    try {
        $detail = $code | & $python - (Join-Path $projectRoot "data\crypto_trading.db") $RunId 2>&1
        if ($LASTEXITCODE -ne 0) {
            $errorDetail = ($detail -join " ").Trim()
            if ([string]::IsNullOrWhiteSpace($errorDetail)) {
                return "database: status check failed exit_code=$LASTEXITCODE"
            }
            return "database: status check failed exit_code=$LASTEXITCODE detail=$errorDetail"
        }
        return ($detail -join " ").Trim()
    }
    catch {
        return "database: status check failed $($_.Exception.Message)"
    }
}

function ConvertTo-CompactJson([object]$Value) {
    if ($null -eq $Value) {
        return "{}"
    }
    return ($Value | ConvertTo-Json -Compress -Depth 8)
}

function Get-PostCheckSummary([string]$CheckName, [int]$ExitCode, [object]$ParsedOutput, [string]$ParseError) {
    if ($ExitCode -ne 0) {
        return "${CheckName}: failed exit_code=$ExitCode"
    }
    if ($null -eq $ParsedOutput) {
        return "${CheckName}: failed to parse JSON output detail=$ParseError"
    }

    if ($CheckName -eq "db status") {
        $latestRun = if ($null -ne $ParsedOutput.latest_run) {
            "$($ParsedOutput.latest_run.run_id)/$($ParsedOutput.latest_run.status)"
        } else {
            "none"
        }
        return (
            "db status: schema=$($ParsedOutput.schema_version) " +
            "tables_ok=$($ParsedOutput.tables_ok) " +
            "indexes_ok=$($ParsedOutput.indexes_ok) " +
            "foreign_keys=$($ParsedOutput.foreign_keys) " +
            "latest_run=$latestRun " +
            "open_plans=$($ParsedOutput.open_plan_count)"
        )
    }

    $observation = $ParsedOutput.observation_totals
    return (
        "paper db-summary: data_quality_counts=$(ConvertTo-CompactJson $ParsedOutput.data_quality_counts) " +
        "data_quality_buy_counts=$(ConvertTo-CompactJson $ParsedOutput.data_quality_buy_counts) " +
        "scans=$($observation.scan_count) " +
        "candidates=$($observation.candidate_count) " +
        "buy_candidates=$($observation.buy_candidate_count) " +
        "paper_plans=$($observation.paper_plan_count)"
    )
}

function Invoke-PostDailyCheck([string]$CheckName, [string[]]$CommandArgs) {
    $commandText = "python " + ($CommandArgs -join " ")
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] post_daily_check start name=$CheckName command=$commandText"
    $outputLines = New-Object System.Collections.Generic.List[string]
    & $python @CommandArgs 2>&1 | ForEach-Object {
        $line = $_.ToString()
        $outputLines.Add($line)
        Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] [$CheckName] $line"
    }
    $exitCode = $LASTEXITCODE
    $parsedOutput = $null
    $parseError = $null
    $rawOutput = ($outputLines -join "`n").Trim()
    if ($exitCode -eq 0 -and -not [string]::IsNullOrWhiteSpace($rawOutput)) {
        try {
            $parsedOutput = $rawOutput | ConvertFrom-Json
        }
        catch {
            $parseError = $_.Exception.Message
            $jsonStart = $rawOutput.IndexOf("{")
            $jsonEnd = $rawOutput.LastIndexOf("}")
            if ($jsonStart -ge 0 -and $jsonEnd -gt $jsonStart) {
                try {
                    $parsedOutput = $rawOutput.Substring($jsonStart, $jsonEnd - $jsonStart + 1) | ConvertFrom-Json
                    $parseError = $null
                }
                catch {
                    $parseError = $_.Exception.Message
                }
            }
        }
    }
    $summary = Get-PostCheckSummary $CheckName $exitCode $parsedOutput $parseError
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] post_daily_check complete name=$CheckName exit_code=$exitCode summary=$summary"
    return [pscustomobject]@{
        Name = $CheckName
        ExitCode = $exitCode
        Summary = $summary
        Succeeded = ($exitCode -eq 0 -and $null -ne $parsedOutput)
    }
}

function Invoke-DailyPostChecks {
    if ($Mode -ne "daily") {
        return @()
    }
    return @(
        (Invoke-PostDailyCheck "db status" @("main.py", "db", "status")),
        (Invoke-PostDailyCheck "paper db-summary" @("main.py", "paper", "db-summary", "--limit", "20"))
    )
}

function Send-TaskNotification([string]$Status, [int]$ExitCode, [string]$ExtraLine, [string]$DatabaseLine, [string[]]$PostCheckSummaries) {
    $webhookUrl = Get-NotifyWebhookUrl
    if ([string]::IsNullOrWhiteSpace($webhookUrl)) {
        Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] notification skipped: no WeCom webhook env var"
        return
    }

    $statusText = switch ($Status) {
        "success" { "completed"; break }
        "warning" { "completed with post-check warnings"; break }
        default { "failed" }
    }
    $title = "CryptoTrading $label $statusText"
    $lines = @(
        "## $title",
        "- mode: $Mode",
        "- time: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')",
        "- exit_code: $ExitCode",
        "- host: $env:COMPUTERNAME",
        "- project: $projectRoot"
    )
    if (-not [string]::IsNullOrWhiteSpace($ExtraLine)) {
        $lines += "- detail: $ExtraLine"
    }
    if (-not [string]::IsNullOrWhiteSpace($DatabaseLine)) {
        $lines += "- $DatabaseLine"
    }
    if ($null -ne $PostCheckSummaries -and @($PostCheckSummaries).Count -gt 0) {
        $lines += "### post-daily checks"
        foreach ($summary in $PostCheckSummaries) {
            $lines += "- $summary"
        }
    }
    $body = @{
        msgtype = "markdown"
        markdown = @{
            content = ($lines -join "`n")
        }
    } | ConvertTo-Json -Depth 4

    try {
        Invoke-RestMethod -Uri $webhookUrl -Method Post -ContentType "application/json; charset=utf-8" -Body $body -TimeoutSec 15 | Out-Null
        Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] notification sent status=$Status"
    }
    catch {
        Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] notification failed: $($_.Exception.Message)"
    }
}

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
Set-Location $projectRoot
Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] === $label start ==="

if (-not (Test-Path -LiteralPath $python)) {
    throw "Configured Python interpreter not found: $python"
}

$taskOutput = New-Object System.Collections.Generic.List[string]
& $python @commandArgs 2>&1 | ForEach-Object {
    $line = $_.ToString()
    $taskOutput.Add($line)
    Write-LogLine $line
}
$exitCode = $LASTEXITCODE
$runId = Get-RunIdFromOutput $taskOutput.ToArray()
$databaseLine = Get-DatabaseRunDetail $runId

if ($exitCode -ne 0) {
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] === $label failed exit_code=$exitCode ==="
    Send-TaskNotification "failed" $exitCode "See $logPath" $databaseLine
    exit $exitCode
}

foreach ($step in $successSteps) {
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] $step"
}
$postDailyChecks = @(Invoke-DailyPostChecks)
$postCheckSummaries = @($postDailyChecks | ForEach-Object { $_.Summary })
$postCheckFailures = @($postDailyChecks | Where-Object { -not $_.Succeeded })
$notificationStatus = if ($postCheckFailures.Count -gt 0) { "warning" } else { "success" }
if ($postCheckFailures.Count -gt 0) {
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] post-daily checks completed with warnings count=$($postCheckFailures.Count)"
} elseif ($postDailyChecks.Count -gt 0) {
    Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] post-daily checks completed successfully count=$($postDailyChecks.Count)"
}
Write-LogLine "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')] === $label complete ==="
Send-TaskNotification $notificationStatus 0 "See $logPath" $databaseLine $postCheckSummaries
exit 0
