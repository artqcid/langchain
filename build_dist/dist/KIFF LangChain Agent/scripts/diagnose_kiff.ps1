# diagnose_kiff.ps1
# Diagnosescript für KIFF LangChain Systemkonfiguration

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "KIFF DIAGNOSTICS" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# 1. Python Umgebung
Write-Host "[1] Python Umgebung" -ForegroundColor Yellow
$python_version = python --version 2>&1
Write-Host "  Python: $python_version"
Write-Host "  Python-Pfad: $(python -c 'import sys; print(sys.executable)')"

# 2. Installierte Pakete
Write-Host "`n[2] Erforderliche Python-Pakete" -ForegroundColor Yellow
$required_packages = @("streamlit", "langchain", "requests")
foreach ($package in $required_packages) {
    $installed = python -c "import $package; print('✓ OK')" 2>&1
    if ($installed -like "*✓*") {
        Write-Host "  ✓ $package" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $package FEHLT" -ForegroundColor Red
    }
}

# 3. llama-server
Write-Host "`n[3] llama-server" -ForegroundColor Yellow
$llama_server_path = "c:\llama\llama-server.exe"
if (Test-Path $llama_server_path) {
    Write-Host "  ✓ Gefunden: $llama_server_path" -ForegroundColor Green
    $version = & $llama_server_path --version 2>&1 | Select-Object -First 1
    Write-Host "  Version: $version"
} else {
    Write-Host "  ✗ NICHT GEFUNDEN: $llama_server_path" -ForegroundColor Red
}

# 4. Modelle
Write-Host "`n[4] AI-Modelle" -ForegroundColor Yellow
$models = @(
    @{ name = "llama2"; path = "d:\AI-Models\llama\llama2\llama2_7b_chat_uncensored.Q4_K_M.gguf" },
    @{ name = "mistral"; path = "D:\AI-Models\llama\mistral\mistral-7b-instruct-v0.2.Q4_K_M.gguf" }
)

foreach ($model in $models) {
    if (Test-Path $model.path) {
        $size_mb = [math]::Round((Get-Item $model.path).Length / 1MB, 2)
        Write-Host "  ✓ $($model.name): $size_mb MB" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $($model.name) FEHLT: $($model.path)" -ForegroundColor Red
    }
}

# 5. Konfigurationsdateien
Write-Host "`n[5] Konfigurationsdateien" -ForegroundColor Yellow
$config_files = @(
    "config\models_kiff.json",
    "config\servers_kiff.json",
    "config\profiles_kiff.json",
    "scripts\launch_llama_server_kiff.ps1",
    "scripts\launch_mcp_server_kiff.ps1"
)

foreach ($file in $config_files) {
    if (Test-Path $file) {
        Write-Host "  ✓ $file" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $file FEHLT" -ForegroundColor Red
    }
}

# 6. Dokumentordner
Write-Host "`n[6] Dokumentordner" -ForegroundColor Yellow
if (Test-Path "documents\input") {
    Write-Host "  ✓ documents\input" -ForegroundColor Green
} else {
    Write-Host "  ✗ documents\input FEHLT" -ForegroundColor Red
}
if (Test-Path "documents\output") {
    Write-Host "  ✓ documents\output" -ForegroundColor Green
} else {
    Write-Host "  ✗ documents\output FEHLT" -ForegroundColor Red
}

# 7. MCP Server
Write-Host "`n[7] MCP Context Sets" -ForegroundColor Yellow
if (Test-Path "C:\mcp\web_context_sets.json") {
    Write-Host "  ✓ C:\mcp\web_context_sets.json" -ForegroundColor Green
} else {
    Write-Host "  ✗ C:\mcp\web_context_sets.json FEHLT" -ForegroundColor Red
}

# 8. Ports prüfen
Write-Host "`n[8] Ports" -ForegroundColor Yellow
$port_8080 = Get-NetTCPConnection -LocalPort 8080 -ErrorAction SilentlyContinue
if ($port_8080) {
    Write-Host "  ⚠ Port 8080 (llama-server) wird bereits genutzt" -ForegroundColor Yellow
    $proc = Get-Process -PID $port_8080.OwningProcess
    Write-Host "    Prozess: $($proc.Name) (PID $($proc.Id))" -ForegroundColor Yellow
} else {
    Write-Host "  ✓ Port 8080 (llama-server) frei" -ForegroundColor Green
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "DIAGNOSTIK ABGESCHLOSSEN" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan
