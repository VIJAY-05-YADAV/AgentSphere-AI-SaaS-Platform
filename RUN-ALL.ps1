$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot

$failed = 0

function Run-Check {
    param([string]$Name, [string]$Command, [string[]]$Arguments)

    Write-Host "`n========== $Name ==========" -ForegroundColor Cyan
    & $Command @Arguments
    if ($LASTEXITCODE -ne 0) {
        Write-Host "$Name : FAILED" -ForegroundColor Red
        $script:failed++
    } else {
        Write-Host "$Name : PASSED" -ForegroundColor Green
    }
}

Write-Host "`nAGENTSPHERE COMPLETE VERIFICATION" -ForegroundColor Yellow

Run-Check "Docker Compose Configuration" "docker" @("compose","config","--quiet")

Run-Check "Docker Containers" "docker" @("compose","up","--build","-d")

Run-Check "API TypeScript Build" "docker" @("compose","exec","-T","api","npm","run","build")

Run-Check "API Automated Tests" "docker" @("compose","exec","-T","api","npm","test","--","--reporter=verbose")

Write-Host "`n========== PYTHON TEST DISCOVERY ==========" -ForegroundColor Cyan
$pythonTests = Get-ChildItem ".\services\analytics" -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match '^test_.*\.py$|.*_test\.py$' }

if (!$pythonTests) {
    Write-Host "No Python test files found in services/analytics." -ForegroundColor Red
    $failed++
} else {
    Run-Check "Python Tests" "docker" @("compose","exec","-T","analytics","pytest","-q")
}

Write-Host "`n========== API HEALTH ==========" -ForegroundColor Cyan
try {
    $health = Invoke-RestMethod "http://localhost:4000/health" -TimeoutSec 15
    $health | Format-List
    if ($health.status -ne "ok") { $failed++ }
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    $failed++
}

Write-Host "`n========== ANALYTICS HEALTH ==========" -ForegroundColor Cyan
try {
    $health = Invoke-RestMethod "http://localhost:8000/health" -TimeoutSec 15
    $health | Format-List
    if ($health.status -ne "ok") { $failed++ }
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    $failed++
}

Write-Host "`n========== FRONTEND CHECK ==========" -ForegroundColor Cyan
try {
    $web = Invoke-WebRequest "http://localhost:3000" -UseBasicParsing -TimeoutSec 20
    Write-Host "Frontend HTTP Status: $($web.StatusCode)"
    if ($web.StatusCode -ne 200) { $failed++ }
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    $failed++
}

Write-Host "`n========== CONTAINER STATUS ==========" -ForegroundColor Cyan
docker compose ps

Write-Host "`n========== FINAL RESULT ==========" -ForegroundColor Yellow
if ($failed -eq 0) {
    Write-Host "ALL AVAILABLE CHECKS PASSED" -ForegroundColor Green
} else {
    Write-Host "$failed CHECK(S) NEED ATTENTION" -ForegroundColor Red
}
