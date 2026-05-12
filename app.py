from __future__ import annotations
import argparse, json
from pathlib import Path
from typing import Any


def detect_gpu_backend() -> dict[str, Any]:
    backend = {"enabled": False, "name": "cpu", "details": "No GPU backend detected."}
    try:
        import torch  # type: ignore
        if torch.cuda.is_available():
            return {"enabled": True, "name": "cuda", "details": f"CUDA device detected: {torch.cuda.get_device_name(0)}"}
    except Exception:
        pass
    try:
        import onnxruntime as ort  # type: ignore
        if "DmlExecutionProvider" in ort.get_available_providers():
            return {"enabled": True, "name": "directml", "details": "DirectML provider detected via ONNX Runtime."}
    except Exception:
        pass
    return backend


def load_config(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="agents/sdlc_agents_windows.json")
    parser.add_argument("--output", default="artifacts/execution_plan.json")
    args = parser.parse_args()

    cfg = load_config(Path(args.config))
    gpu = detect_gpu_backend()
    out = {
        "platform": cfg.get("platform", {}),
        "gpu": gpu,
        "agent_count": len(cfg.get("agents", [])),
        "agents": cfg.get("agents", []),
        "workflow_steps": cfg.get("workflows", {}).get("sprint_execution", {}).get("steps", [])
    }
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"SDLC Windows app complete. Backend={gpu['name']} enabled={gpu['enabled']}")


if __name__ == "__main__":
    main()
