"""
File Watcher Module
Watches Needs_Action folder and creates plan files when new tasks appear.
"""

import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime
from planner import create_plan
from logger import log_event


class NeedsActionHandler(FileSystemEventHandler):
    """Handles new files in Needs_Action folder."""

    def __init__(self, vault_path):
        self.vault_path = vault_path
        self.needs_action_path = os.path.join(vault_path, "Needs_Action")
        self.plans_path = os.path.join(vault_path, "Plans")
        self.pending_path = os.path.join(vault_path, "Pending_Approval")

    def on_created(self, event):
        """Triggered when a new file is created."""
        if event.is_directory:
            return

        if not event.src_path.endswith('.md'):
            return

        print(f"[FILE WATCHER] New task detected: {event.src_path}")

        # Wait a moment to ensure file is fully written
        time.sleep(0.5)

        # Read the task file
        try:
            with open(event.src_path, 'r', encoding='utf-8') as f:
                task_content = f.read()

            # Extract filename
            filename = os.path.basename(event.src_path)
            task_name = os.path.splitext(filename)[0]

            # Create plan
            plan_content = create_plan(task_name, task_content)

            # Save plan to Plans folder
            plan_filename = f"PLAN_{task_name}.md"
            plan_path = os.path.join(self.plans_path, plan_filename)

            with open(plan_path, 'w', encoding='utf-8') as f:
                f.write(plan_content)

            print(f"[FILE WATCHER] Plan created: {plan_path}")

            # Move to Pending_Approval
            pending_path = os.path.join(self.pending_path, plan_filename)
            os.rename(plan_path, pending_path)

            print(f"[FILE WATCHER] Moved to Pending_Approval: {pending_path}")

            # Log the event
            log_event("plan_created", {
                "task_file": filename,
                "plan_file": plan_filename,
                "timestamp": datetime.now().isoformat()
            })

        except Exception as e:
            print(f"[FILE WATCHER] Error processing {event.src_path}: {e}")
            log_event("error", {
                "module": "file_watcher",
                "error": str(e),
                "file": event.src_path,
                "timestamp": datetime.now().isoformat()
            })


def start_file_watcher(vault_path):
    """Start watching the Needs_Action folder."""
    needs_action_path = os.path.join(vault_path, "Needs_Action")

    event_handler = NeedsActionHandler(vault_path)
    observer = Observer()
    observer.schedule(event_handler, needs_action_path, recursive=False)
    observer.start()

    print(f"[FILE WATCHER] Started watching: {needs_action_path}")

    return observer
