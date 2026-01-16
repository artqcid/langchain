# launch_llama_server_kiff.ps1
# Startet llama.cpp Server mit dem angegebenen Modell und optional LoRA Adapter
# Parameter:
#   $model_path: Pfad zum GGUF Modell
#   $gpu_layers: Anzahl GPU-Layer
#   $context_size: Context-Größe
#   $lora_path: (Optional) Pfad zum LoRA Adapter

param(
    [Parameter(Mandatory=$true)]
    [string]$model_path,
    
    [Parameter(Mandatory=$true)]
    [int]$gpu_layers,
    
    [Parameter(Mandatory=$true)]
    [int]$context_size,
    
    [Parameter(Mandatory=$false)]
    [string]$lora_path = ""
)

# Existierende llama-server Instanzen beenden
Write-Host "[KIFF] Stoppe existierende llama-server Instanzen..." -ForegroundColor Yellow
Get-Process llama-server -ErrorAction SilentlyContinue | Stop-Process -Force
Start-Sleep -Milliseconds 500

# Base Argumente für llama-server
$args = @(
    "--model", $model_path,
    "--port", "8080",
    "--ctx-size", $context_size.ToString(),
    "--batch-size", "128",
    "--ubatch-size", "64",
    "--parallel", "1",
    "--threads", "6",
    "--n-gpu-layers", $gpu_layers.ToString(),
    "--temp", "0.1",
    "--top-k", "40",
    "--top-p", "0.9",
    "--repeat-penalty", "1.2",
    "--repeat-last-n", "256",
    "--cache-type-k", "q4_0",
    "--no-mmap",
    "--cache-ram", "0"
)

# LoRA Adapter hinzufügen, falls vorhanden
if ($lora_path -and (Test-Path $lora_path)) {
    Write-Host "[KIFF] LoRA Adapter geladen: $lora_path" -ForegroundColor Green
    $args += "--lora", $lora_path
}

# llama-server starten
Write-Host "[KIFF] Starte llama.cpp Server..." -ForegroundColor Green
Write-Host "[KIFF] Modell: $model_path" -ForegroundColor Cyan
Write-Host "[KIFF] GPU-Layer: $gpu_layers | Context: $context_size" -ForegroundColor Cyan

# Mit Start-Process für Hintergrund-Ausführung
# Verwende absoluten Pfad zu llama-server.exe
$llama_server_path = "C:\llama\llama-server.exe"
if (-not (Test-Path $llama_server_path)) {
    Write-Host "[KIFF] ERROR: llama-server.exe nicht gefunden: $llama_server_path" -ForegroundColor Red
    Write-Host "[KIFF] Bitte stelle sicher, dass llama.cpp in c:\llama installiert ist" -ForegroundColor Red
    exit 1
}

$process = Start-Process `
    -FilePath $llama_server_path `
    -ArgumentList $args `
    -NoNewWindow `
    -PassThru

Write-Host "[KIFF] Server-Prozess gestartet (PID: $($process.Id))" -ForegroundColor Green
Write-Host "[KIFF] Lauscht auf http://localhost:8080" -ForegroundColor Green
