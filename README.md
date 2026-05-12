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
## Files
- `app.py` - Tkinter desktop application window (dashboard + chatbot + progress bar).
- `agents/sdlc_agents_windows.json` - runtime config for the app.
- `agents/sdlc_agents_windows.yaml` - extended role specification.
- `requirements.txt` - Windows dependency markers for GPU libraries.

## Run on Windows (PowerShell)
# SDLC Agents Windows Application (GPU-Ready)

A Windows-ready SDLC application is included in this repository.

## Application files
- `app.py` - executable application for Windows orchestration and GPU backend detection.
- `agents/sdlc_agents_windows.json` - application config consumed directly by the app.
- `agents/sdlc_agents_windows.yaml` - extended human-readable role specification.

## Run on Windows PowerShell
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
## Dashboard features
1. **Dashboard panel** shows platform and GPU backend status.
2. **Chat bot panel** accepts user input and suggests which SDLC role(s) should handle the request.
3. **Work progress bar** updates during sprint workflow execution.
4. **Export Plan** writes `artifacts/execution_plan.json` with current state.

## GPU behavior
The app prefers:
1. CUDA (`torch`)
2. DirectML (`onnxruntime` DML provider on Windows)
3. CPU fallback
python .\app.py --config .\agents\sdlc_agents_windows.json --output .\artifacts\execution_plan.json
```

## GPU support
The app attempts to run with:
1. CUDA (PyTorch)
2. DirectML (ONNX Runtime on Windows)
3. CPU fallback

The selected backend is shown in the console and written to the output JSON.
