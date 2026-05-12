# SDLC Agents for Windows Software Teams

This repository contains a ready-to-use SDLC multi-agent definition for a software company running on **Windows OS**.

## Included roles

- Product Manager / Owner
- Software Developer
- UI/UX Designer
- Tester / QA Engineer
- DevOps Engineer
- Project Manager / Scrum Master

## File

- `agents/sdlc_agents_windows.yaml`: Agent definitions, responsibilities, outputs, KPIs, and a Windows execution section.

## Quick start (PowerShell)

```powershell
New-Item -ItemType Directory -Force .\artifacts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python .\orchestrator.py --config .\agents\sdlc_agents_windows.yaml
```

## Notes

- The YAML is tool-agnostic and can be adapted for internal orchestration scripts.
- The role definitions are designed for agile sprint delivery with clear handoffs.
