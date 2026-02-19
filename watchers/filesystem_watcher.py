"""File system watcher that monitors Vault/Inbox/ for new files."""

import sys
import time
import shutil
from pathlib import Path
from datetime import datetime, timezone

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent

from base_watcher import BaseWatcher


class InboxHandler(FileSystemEventHandler):
    """Handles new files appearing in the Inbox folder."""

    def __init__(self, watcher: "FileSystemWatcher"):
        super().__init__()
        self.watcher = watcher

    def on_created(self, event):
        if event.is_directory:
            return
        # Small delay to ensure file is fully written
        time.sleep(0.5)
        self.watcher.process_new_file(Path(event.src_path))


class FileSystemWatcher(BaseWatcher):
    """Watches Vault/Inbox/ and creates action files in Vault/Needs_Action/."""

    def __init__(self, vault_path: str):
        super().__init__(vault_path)
        self.inbox_path = self.vault_path / "Inbox"
        self.inbox_path.mkdir(parents=True, exist_ok=True)
        self.needs_action_path.mkdir(parents=True, exist_ok=True)
        self.observer = Observer()

    def start(self):
        """Start watching the Inbox folder."""
        handler = InboxHandler(self)
        self.observer.schedule(handler, str(self.inbox_path), recursive=False)
        self.observer.start()
        print(f"[Watcher] Monitoring: {self.inbox_path}")
        print("[Watcher] Press Ctrl+C to stop.")
        self.log_action(
            action="File system watcher started",
            source=str(self.inbox_path),
            result="running",
        )
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        """Stop the watcher."""
        self.observer.stop()
        self.observer.join()
        print("[Watcher] Stopped.")
        self.log_action(
            action="File system watcher stopped",
            source=str(self.inbox_path),
            result="stopped",
        )

    def process_new_file(self, filepath: Path):
        """Process a newly detected file in the Inbox."""
        if not filepath.exists():
            return

        print(f"[Watcher] New file detected: {filepath.name}")

        try:
            content = filepath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            content = f"_Binary file detected: {filepath.name}_"
        except Exception as e:
            content = f"_Error reading file: {e}_"

        metadata = {
            "source": filepath.name,
            "detected_at": datetime.now(timezone.utc).isoformat(),
            "original_path": str(filepath),
            "status": "new",
            "priority": "P3",
        }

        action_path = self.create_action_file(
            source_filename=filepath.name,
            content=f"# Inbox Item: {filepath.name}\n\n{content}",
            metadata=metadata,
        )

        # Move original to a processed subfolder to avoid re-triggering
        processed_dir = self.inbox_path / ".processed"
        processed_dir.mkdir(exist_ok=True)
        dest = processed_dir / filepath.name
        shutil.move(str(filepath), str(dest))

        print(f"[Watcher] Action file created: {action_path.name}")


if __name__ == "__main__":
    vault = str(Path(__file__).resolve().parent.parent / "Vault")
    if len(sys.argv) > 1:
        vault = sys.argv[1]
    watcher = FileSystemWatcher(vault)
    watcher.start()
