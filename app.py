from __future__ import annotations

import argparse
import json
import queue
import threading
import time
from pathlib import Path
from typing import Any

import tkinter as tk
from tkinter import ttk, messagebox

import argparse, json
from pathlib import Path
from typing import Any


def detect_gpu_backend() -> dict[str, Any]:
    backend = {"enabled": False, "name": "cpu", "details": "No GPU backend detected."}
    try:
        import torch  # type: ignore

        if torch.cuda.is_available():
            return {
                "enabled": True,
                "name": "cuda",
                "details": f"CUDA device detected: {torch.cuda.get_device_name(0)}",
            }
    except Exception:
        pass

    try:
        import onnxruntime as ort  # type: ignore

        if "DmlExecutionProvider" in ort.get_available_providers():
            return {
                "enabled": True,
                "name": "directml",
                "details": "DirectML provider detected via ONNX Runtime.",
            }
    except Exception:
        pass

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


class SDLCDashboardApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("SDLC Agents Dashboard (Windows)")
        self.root.geometry("980x680")

        self.config_path = Path("agents/sdlc_agents_windows.json")
        self.output_path = Path("artifacts/execution_plan.json")
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        self.config = load_config(self.config_path)
        self.gpu = detect_gpu_backend()

        self.progress_events: queue.Queue[int] = queue.Queue()
        self._build_ui()
        self._render_dashboard()

    def _build_ui(self) -> None:
        main = ttk.Frame(self.root, padding=12)
        main.pack(fill="both", expand=True)
        top = ttk.Frame(main)
        top.pack(fill="x")
        self.platform_label = ttk.Label(top, text="Platform: -")
        self.platform_label.pack(side="left", padx=(0, 16))
        self.gpu_label = ttk.Label(top, text="GPU: -")
        self.gpu_label.pack(side="left", padx=(0, 16))
        ttk.Button(top, text="Refresh GPU", command=self._refresh_gpu).pack(side="right")

        middle = ttk.Panedwindow(main, orient="horizontal")
        middle.pack(fill="both", expand=True, pady=10)
        left = ttk.Frame(middle, padding=8)
        middle.add(left, weight=1)

        top = ttk.Frame(main)
        top.pack(fill="x")

        self.platform_label = ttk.Label(top, text="Platform: -")
        self.platform_label.pack(side="left", padx=(0, 16))

        self.gpu_label = ttk.Label(top, text="GPU: -")
        self.gpu_label.pack(side="left", padx=(0, 16))

        refresh_btn = ttk.Button(top, text="Refresh GPU", command=self._refresh_gpu)
        refresh_btn.pack(side="right")

        middle = ttk.Panedwindow(main, orient="horizontal")
        middle.pack(fill="both", expand=True, pady=10)

        left = ttk.Frame(middle, padding=8)
        middle.add(left, weight=1)

        ttk.Label(left, text="Agents", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.agent_list = tk.Listbox(left, height=20)
        self.agent_list.pack(fill="both", expand=True, pady=(6, 0))

        right = ttk.Frame(middle, padding=8)
        middle.add(right, weight=2)
        ttk.Label(right, text="Chat Bot", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.chat_log = tk.Text(right, state="disabled", wrap="word", height=22)
        self.chat_log.pack(fill="both", expand=True, pady=(6, 8))

        ttk.Label(right, text="Chat Bot", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.chat_log = tk.Text(right, state="disabled", wrap="word", height=22)
        self.chat_log.pack(fill="both", expand=True, pady=(6, 8))

        chat_input_frame = ttk.Frame(right)
        chat_input_frame.pack(fill="x")
        self.chat_entry = ttk.Entry(chat_input_frame)
        self.chat_entry.pack(side="left", fill="x", expand=True)
        self.chat_entry.bind("<Return>", lambda _: self._send_chat())
        ttk.Button(chat_input_frame, text="Send", command=self._send_chat).pack(side="left", padx=(8, 0))

        bottom = ttk.LabelFrame(main, text="Work Progress", padding=10)
        bottom.pack(fill="x")
        self.progress = ttk.Progressbar(bottom, mode="determinate", maximum=100)
        self.progress.pack(fill="x")

        self.progress = ttk.Progressbar(bottom, mode="determinate", maximum=100)
        self.progress.pack(fill="x")

        actions = ttk.Frame(bottom)
        actions.pack(fill="x", pady=(8, 0))
        ttk.Button(actions, text="Start Workflow", command=self._start_workflow).pack(side="left")
        ttk.Button(actions, text="Export Plan", command=self._export_plan).pack(side="left", padx=8)

    def _render_dashboard(self) -> None:
        platform = self.config.get("platform", {})
        self.platform_label.config(text=f"Platform: {platform.get('os', '-')} / {platform.get('shell', '-')}")
        self.gpu_label.config(text=f"GPU: {self.gpu['name']} (enabled={self.gpu['enabled']})")
        self.agent_list.delete(0, tk.END)
        for agent in self.config.get("agents", []):
            self.agent_list.insert(tk.END, f"{agent.get('title')} ({agent.get('id')})")

        self.agent_list.delete(0, tk.END)
        for agent in self.config.get("agents", []):
            self.agent_list.insert(tk.END, f"{agent.get('title')} ({agent.get('id')})")

        self._append_chat("bot", "Dashboard ready. Enter instructions for SDLC agents.")

    def _append_chat(self, sender: str, message: str) -> None:
        self.chat_log.configure(state="normal")
        self.chat_log.insert(tk.END, f"[{sender.upper()}] {message}\n")
        self.chat_log.configure(state="disabled")
        self.chat_log.see(tk.END)

    def _send_chat(self) -> None:
        text = self.chat_entry.get().strip()
        if not text:
            return
        self.chat_entry.delete(0, tk.END)
        self._append_chat("you", text)

        # lightweight rule-based chatbot routing inputs to role suggestions
        lowered = text.lower()
        if "requirement" in lowered or "priority" in lowered:
            response = "Route to Product Manager/Owner: refine backlog and acceptance criteria."
        elif "design" in lowered or "ui" in lowered or "ux" in lowered:
            response = "Route to UI/UX Designer: create flow and prototype updates."
        elif "test" in lowered or "bug" in lowered:
            response = "Route to QA Engineer: prepare test plan and validate regression coverage."
        elif "deploy" in lowered or "pipeline" in lowered or "infra" in lowered:
            response = "Route to DevOps Engineer: update CI/CD and deployment runbook."
        else:
            response = "Route to Software Developer + Scrum Master: estimate, implement, and track blockers."
        self._append_chat("bot", response)

    def _refresh_gpu(self) -> None:
        self.gpu = detect_gpu_backend()
        self.gpu_label.config(text=f"GPU: {self.gpu['name']} (enabled={self.gpu['enabled']})")
        self._append_chat("bot", f"GPU backend refreshed: {self.gpu['details']}")

    def _start_workflow(self) -> None:
        self.progress["value"] = 0
        self._append_chat("bot", "Workflow started.")
        threading.Thread(target=self._workflow_runner, daemon=True).start()
        thread = threading.Thread(target=self._workflow_runner, daemon=True)
        thread.start()
        self.root.after(100, self._drain_progress)

    def _workflow_runner(self) -> None:
        steps = self.config.get("workflows", {}).get("sprint_execution", {}).get("steps", [])
        total = max(1, len(steps))
        for idx, _ in enumerate(steps, start=1):
            time.sleep(0.6)
            self.progress_events.put(int((idx / total) * 100))
            self.progress_events.put(-idx)
        for idx, step in enumerate(steps, start=1):
            time.sleep(0.6)
            progress = int((idx / total) * 100)
            self.progress_events.put(progress)
            self.progress_events.put(-idx)  # marker for chat updates

    def _drain_progress(self) -> None:
        steps = self.config.get("workflows", {}).get("sprint_execution", {}).get("steps", [])
        updated = False
        while not self.progress_events.empty():
            value = self.progress_events.get_nowait()
            updated = True
            if value >= 0:
                self.progress["value"] = value
            else:
                i = abs(value) - 1
                if 0 <= i < len(steps):
                    self._append_chat("bot", f"Step complete: {steps[i]}")
                step_index = abs(value) - 1
                if 0 <= step_index < len(steps):
                    self._append_chat("bot", f"Step complete: {steps[step_index]}")
        if updated and self.progress["value"] >= 100:
            self._append_chat("bot", "Workflow complete.")
            return
        self.root.after(150, self._drain_progress)

    def _export_plan(self) -> None:
        plan = {
            "platform": self.config.get("platform", {}),
            "gpu": self.gpu,
            "agents": self.config.get("agents", []),
            "workflow_steps": self.config.get("workflows", {}).get("sprint_execution", {}).get("steps", []),
            "progress": int(self.progress["value"]),
        }
        self.output_path.write_text(json.dumps(plan, indent=2), encoding="utf-8")
        messagebox.showinfo("Export Complete", f"Execution plan exported to:\n{self.output_path}")


def run_headless(config_path: Path, output_path: Path) -> None:
    cfg = load_config(config_path)
    gpu = detect_gpu_backend()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps({"platform": cfg.get("platform", {}), "gpu": gpu}, indent=2), encoding="utf-8")
    print(f"Headless run complete. Backend={gpu['name']} enabled={gpu['enabled']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Windows SDLC dashboard app")
    parser.add_argument("--headless", action="store_true", help="Run without UI and export minimal artifact")
def main() -> None:
    root = tk.Tk()
    SDLCDashboardApp(root)
    root.mainloop()
def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="agents/sdlc_agents_windows.json")
    parser.add_argument("--output", default="artifacts/execution_plan.json")
    args = parser.parse_args()

    if args.headless:
        run_headless(Path(args.config), Path(args.output))
        return

    print("Launching SDLC Agents Dashboard window...")
    root = tk.Tk()
    SDLCDashboardApp(root)
    root.mainloop()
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
