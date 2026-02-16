"""
Approval Watcher Module
Watches Approved folder and moves files to Done when approved.
"""

import os
import shutil
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime
from logger import log_event


class ApprovedHandler(FileSystemEventHandler):
    """Handles approved files."""

    def __init__(self, vault_path):
        self.vault_path = vault_path
        self.approved_path = os.path.join(vault_path, "Approved")
        self.done_path = os.path.join(vault_path, "Done")

    def on_created(self, event):
        """Triggered when a file is moved to Approved."""
        if event.is_directory:
            return

        if not event.src_path.endswith('.md'):
            return

        print(f"[APPROVAL WATCHER] Approved file detected: {event.src_path}")

        # Wait a moment to ensure file is fully written
        time.sleep(0.5)

        try:
            filename = os.path.basename(event.src_path)

            # Read the approved plan
            with open(event.src_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Add completion metadata
            completion_note = f"\n\n---\n\n**Approved:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n**Status:** Completed\n"
            updated_content = content + completion_note

            # Move to Done folder
            done_file_path = os.path.join(self.done_path, filename)

            with open(done_file_path, 'w', encoding='utf-8') as f:
                f.write(updated_content)

            # Remove from Approved folder
            os.remove(event.src_path)

            print(f"[APPROVAL WATCHER] Moved to Done: {done_file_path}")

            # Log the event
            log_event("task_completed", {
                "file": filename,
                "timestamp": datetime.now().isoformat()
            })

        except Exception as e:
            print(f"[APPROVAL WATCHER] Error processing {event.src_path}: {e}")
            log_event("error", {
                "module": "approval_watcher",
                "error": str(e),
                "file": event.src_path,
                "timestamp": datetime.now().isoformat()
            })


def start_approval_watcher(vault_path):
    """Start watching the Approved folder."""
    approved_path = os.path.join(vault_path, "Approved")

    event_handler = ApprovedHandler(vault_path)
    observer = Observer()
    observer.schedule(event_handler, approved_path, recursive=False)
    observer.start()

    print(f"[APPROVAL WATCHER] Started watching: {approved_path}")

    return observer
