"""
AI Employee Orchestrator
Main entry point for the Bronze Tier Personal AI Employee system.
"""

import os
import sys
import time
from datetime import datetime

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from file_watcher import start_file_watcher
from approval_watcher import start_approval_watcher
from briefing_generator import save_briefing
from logger import log_event


def get_vault_path():
    """Get the vault path."""
    return os.path.join(os.path.dirname(__file__), 'Vault')


def update_dashboard(vault_path):
    """Update the dashboard with current status."""

    dashboard_path = os.path.join(vault_path, "Dashboard.md")

    # Count files in each folder
    needs_action = len([f for f in os.listdir(os.path.join(vault_path, "Needs_Action")) if f.endswith('.md')])
    pending = len([f for f in os.listdir(os.path.join(vault_path, "Pending_Approval")) if f.endswith('.md')])
    approved = len([f for f in os.listdir(os.path.join(vault_path, "Approved")) if f.endswith('.md')])
    done = len([f for f in os.listdir(os.path.join(vault_path, "Done")) if f.endswith('.md')])

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    dashboard_content = f"""# AI Employee Dashboard

**Last Updated:** {timestamp}

---

## System Status

🟢 **OPERATIONAL**

All watchers are running and monitoring the vault.

---

## Task Overview

| Status | Count | Folder |
|--------|-------|--------|
| 🔴 Needs Action | {needs_action} | `Needs_Action/` |
| ⏳ Pending Approval | {pending} | `Pending_Approval/` |
| ✅ Approved | {approved} | `Approved/` |
| ✔️ Done | {done} | `Done/` |

---

## Workflow

```
Needs_Action → Plans → Pending_Approval → Approved → Done
                                                    ↓
                                                  Logs
                                                    ↓
                                                Briefings
```

---

## Quick Actions

1. **Add New Task:** Create a `.md` file in `Needs_Action/`
2. **Review Plans:** Check `Pending_Approval/` folder
3. **Approve Task:** Move file from `Pending_Approval/` to `Approved/`
4. **View Logs:** Check `Logs/log.json`
5. **Read Briefings:** Check `Briefings/` folder

---

## Active Watchers

- ✅ File Watcher (monitoring `Needs_Action/`)
- ✅ Approval Watcher (monitoring `Approved/`)

---

## Recent Activity

Check `Logs/log.json` for detailed activity log.

---

*Dashboard auto-updates when orchestrator runs.*
"""

    with open(dashboard_path, 'w', encoding='utf-8') as f:
        f.write(dashboard_content)

    print(f"[ORCHESTRATOR] Dashboard updated: {dashboard_path}")


def main():
    """Main orchestrator function."""

    print("=" * 60)
    print("AI EMPLOYEE - BRONZE TIER")
    print("Personal AI Employee System")
    print("=" * 60)
    print()

    # Get vault path
    vault_path = get_vault_path()
    os.environ['VAULT_PATH'] = vault_path

    print(f"Vault Path: {vault_path}")
    print()

    # Verify vault structure
    required_folders = [
        "Needs_Action",
        "Plans",
        "Pending_Approval",
        "Approved",
        "Done",
        "Logs",
        "Briefings"
    ]

    for folder in required_folders:
        folder_path = os.path.join(vault_path, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"Created folder: {folder}")

    print()
    print("Starting watchers...")
    print()

    # Start watchers
    file_watcher = start_file_watcher(vault_path)
    approval_watcher = start_approval_watcher(vault_path)

    # Update dashboard
    update_dashboard(vault_path)

    # Log system start
    log_event("system_start", {
        "timestamp": datetime.now().isoformat(),
        "vault_path": vault_path
    })

    print()
    print("=" * 60)
    print("SYSTEM READY")
    print("=" * 60)
    print()
    print("Watchers are now monitoring:")
    print("  - Needs_Action/ (for new tasks)")
    print("  - Approved/ (for approved plans)")
    print()
    print("Press Ctrl+C to stop")
    print()

    try:
        # Keep running and update dashboard periodically
        while True:
            time.sleep(60)  # Update every minute
            update_dashboard(vault_path)

    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("SHUTTING DOWN")
        print("=" * 60)
        print()

        # Stop watchers
        file_watcher.stop()
        approval_watcher.stop()

        file_watcher.join()
        approval_watcher.join()

        # Generate final briefing
        print("Generating final briefing...")
        save_briefing(vault_path)

        # Log system stop
        log_event("system_stop", {
            "timestamp": datetime.now().isoformat()
        })

        print()
        print("System stopped successfully.")
        print()


if __name__ == "__main__":
    main()
