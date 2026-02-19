"""Abstract base class for all watchers."""

from abc import ABC, abstractmethod
from pathlib import Path
import json
from datetime import datetime, timezone


class BaseWatcher(ABC):
    """Base class that all watchers must inherit from."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.needs_action_path = self.vault_path / "Needs_Action"
        self.logs_path = self.vault_path / "Logs"

    @abstractmethod
    def start(self):
        """Start the watcher."""

    @abstractmethod
    def stop(self):
        """Stop the watcher."""

    def create_action_file(self, source_filename: str, content: str, metadata: dict) -> Path:
        """Create a metadata-enriched action file in Needs_Action/."""
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H%M%S")
        stem = Path(source_filename).stem
        action_filename = f"{timestamp}_{stem}.md"
        action_path = self.needs_action_path / action_filename

        frontmatter = "---\n"
        for key, value in metadata.items():
            frontmatter += f"{key}: {value}\n"
        frontmatter += "---\n\n"

        action_path.write_text(frontmatter + content, encoding="utf-8")
        self.log_action(
            action=f"Created action file: {action_filename}",
            source=source_filename,
            result="success",
        )
        return action_path

    def log_action(self, action: str, source: str, result: str):
        """Append a JSON log entry to Logs/."""
        self.logs_path.mkdir(parents=True, exist_ok=True)
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        log_file = self.logs_path / f"{today}.json"

        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "action": action,
            "source": source,
            "result": result,
            "agent": self.__class__.__name__,
        }

        entries = []
        if log_file.exists():
            try:
                entries = json.loads(log_file.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, ValueError):
                entries = []

        entries.append(entry)
        log_file.write_text(json.dumps(entries, indent=2), encoding="utf-8")
