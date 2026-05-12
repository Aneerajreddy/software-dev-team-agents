# SDLC Agents Windows Dashboard App (GPU-Ready)

This repository provides a **Windows desktop dashboard** where you can:
- View SDLC agent roles
- Chat with a built-in bot to route inputs to the right agents
- Start a workflow and monitor a visual progress bar
- Export a plan artifact
- Detect and display available GPU backend (CUDA / DirectML / CPU fallback)

## Run the UI (recommended)
```powershell
python .\app.py
```
You should see: `Launching SDLC Agents Dashboard window...` and then the desktop window opens.

## If you only want CLI/headless mode
```powershell
python .\app.py --headless
```
This mode prints a completion line and writes a minimal artifact without opening a window.

## Full setup on Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python .\app.py
```

## Troubleshooting
- If you see a line like `Headless run complete...`, you likely ran with `--headless`.
- If you still see `SDLC Windows app complete...`, your local file is older; pull latest changes and re-run.
- If no window appears, ensure you are running in a desktop session (not headless terminal only).
