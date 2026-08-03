# Backend

Purpose: Core services for the agentic AI: task scheduler, browser agent, extraction pipeline, vector DB connector, and memory manager.

Next steps:
- Create virtual environment and add dependencies (Playwright, BeautifulSoup, PyMuPDF, LangChain, Qdrant client).
- Scaffold API (FastAPI/Express) for local control and RAG queries.

## Setup (Windows)
1. From `c:\Users\asusl\Documents\FAI\Hexagonal\backend` run PowerShell and optionally allow script execution for this session:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.
```

2. Run the provided setup script to create a virtual environment and install dependencies:

```powershell
.\setup_env.ps1
```

Or using CMD:

```batch
setup_env.bat
```

3. Activate the virtual environment:

PowerShell:

```powershell
. .venv\Scripts\Activate.ps1
```

CMD:

```batch
.venv\Scripts\activate.bat
```

Notes:
- Playwright requires browser binaries; the setup scripts run `python -m playwright install` to download them.
- If you prefer pinned versions, edit `requirements.txt` before running the installer.

CI: A GitHub Actions workflow is included at `.github/workflows/ci.yml` that runs the backend unit tests on push and pull requests. The workflow installs only the minimal test/runtime dependencies to keep CI fast.

## Run prototype

1. Start the backend server (PowerShell):

```powershell
.\run_server.ps1
```

2. In another terminal, run the example worker script (PowerShell):

```powershell
.\run_worker_example.ps1
```

Or run the worker directly:

```powershell
. .venv\Scripts\Activate.ps1
python workers\playwright_worker.py <task_id> https://example.com
```

