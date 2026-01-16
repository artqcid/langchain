# stop_mcp_server_kiff.ps1
# Beendet MCP Server Prozess sauber

Write-Host "[KIFF] Stoppe MCP Server..." -ForegroundColor Yellow

$process = Get-Process python -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -like "*web_mcp*" }
if ($process) {
    $process | Stop-Process -Force
    Write-Host "[KIFF] MCP Server gestoppt" -ForegroundColor Green
    Start-Sleep -Milliseconds 500
} else {
    Write-Host "[KIFF] MCP Server war nicht aktiv" -ForegroundColor Gray
}
