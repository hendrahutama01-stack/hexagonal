# Example: create a task then run the Playwright worker to process it
Set-Location -Path (Split-Path -Path $MyInvocation.MyCommand.Definition -Parent)
. .venv\Scripts\Activate.ps1

# create a task via curl (requires jq or manual parse)
$body = '{"goal":"example scrape","url":"https://example.com"}'
$resp = curl -s -X POST "http://127.0.0.1:8000/task" -H "Content-Type: application/json" -d $body
Write-Host "Task create response:`n" $resp

# Parse id roughly
$id = ($resp | ConvertFrom-Json).id
Write-Host "Task id:" $id

# Run worker
python workers\playwright_worker.py $id "https://example.com"
