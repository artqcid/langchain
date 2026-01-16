# launch_mcp_server_kiff.ps1
# Startet MCP (Model Context Protocol) Server für Web-Context-Sets

Write-Host "[KIFF] Starte MCP Server..." -ForegroundColor Green

# Prüfe ob web_mcp.py existiert
$mcp_path = "C:\mcp\web_mcp.py"
if (-not (Test-Path $mcp_path)) {
    Write-Host "[KIFF] ERROR: web_mcp.py nicht gefunden unter $mcp_path" -ForegroundColor Red
    exit 1
}

# Starte web_mcp.py im Hintergrund
$process = Start-Process `
    -FilePath "python" `
    -ArgumentList $mcp_path `
    -NoNewWindow `
    -PassThru

Write-Host "[KIFF] MCP Server gestartet (PID: $($process.Id))" -ForegroundColor Green
Write-Host "[KIFF] Context-Sets geladen aus C:\mcp\" -ForegroundColor Green
