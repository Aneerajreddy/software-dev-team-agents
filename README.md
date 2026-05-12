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
python .\app.py --config .\agents\sdlc_agents_windows.json --output .\artifacts\execution_plan.json
```

## GPU support
The app attempts to run with:
1. CUDA (PyTorch)
2. DirectML (ONNX Runtime on Windows)
3. CPU fallback

The selected backend is shown in the console and written to the output JSON.
