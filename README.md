# SDLC Agents Windows Dashboard App (Local Role LLMs + GPU)

This application now supports **individual local LLMs per team role** and can run model inference on GPU.

## What changed
- Each SDLC role can map to its own local GGUF model.
- Role models are loaded locally through `llama-cpp-python`.
- GPU acceleration is enabled by setting `n_gpu_layers` for each role model.

## Configure local role models
Edit `agents/sdlc_agents_windows.json` under `llm.models` and point each `path` to local model files, for example:
- `models/pm.gguf`
- `models/dev.gguf`
- `models/design.gguf`
- `models/qa.gguf`
- `models/devops.gguf`
- `models/pmgr.gguf`

## Run on Windows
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

## How to use in UI
1. Select an agent role in the left list.
2. Type your prompt in the chat box.
3. The role-specific local LLM answers using its mapped model.
4. Start workflow to track progress bar.

## GPU notes
- CUDA/DirectML backend detection is displayed in the dashboard.
- Per-model `gpu_layers` controls how much inference runs on GPU.
- If model paths are missing, chatbot returns a config warning message.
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
