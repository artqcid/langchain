# stop_llama_server_kiff.ps1
# Beendet llama-server Prozess sauber

Write-Host "[KIFF] Stoppe llama-server..." -ForegroundColor Yellow

$process = Get-Process llama-server -ErrorAction SilentlyContinue
if ($process) {
    $process | Stop-Process -Force
    Write-Host "[KIFF] llama-server gestoppt" -ForegroundColor Green
    Start-Sleep -Milliseconds 500
} else {
    Write-Host "[KIFF] llama-server war nicht aktiv" -ForegroundColor Gray
}
