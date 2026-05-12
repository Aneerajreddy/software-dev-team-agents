# SDLC Agents Windows Dashboard App (GPU-Ready)

This repository provides a **Windows desktop dashboard** where you can:

- View SDLC agent roles
- Chat with a built-in bot to route inputs to the right agents
- Start a workflow and monitor a visual progress bar
- Export a plan artifact
- Detect and display available GPU backend (CUDA / DirectML / CPU fallback)

## Files
- `app.py` - Tkinter desktop application window (dashboard + chatbot + progress bar).
- `agents/sdlc_agents_windows.json` - runtime config for the app.
- `agents/sdlc_agents_windows.yaml` - extended role specification.
- `requirements.txt` - Windows dependency markers for GPU libraries.

## Run on Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python .\app.py
```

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
