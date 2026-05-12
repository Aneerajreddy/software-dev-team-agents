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
