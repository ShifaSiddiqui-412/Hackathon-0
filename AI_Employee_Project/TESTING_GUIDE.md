# AI Employee - Testing Guide

## System Verification

### ✅ All Components Installed

1. **File Watcher** - Monitors `Vault/Needs_Action/`
2. **Planner** - Creates structured plans
3. **Approval Watcher** - Monitors `Vault/Approved/`
4. **Logger** - Logs all events to JSON
5. **CEO Briefing Generator** - Creates daily briefings
6. **Orchestrator** - Coordinates all components
7. **Dashboard** - Real-time status display

---

## How to Run the System

### Start the System

```bash
# Activate virtual environment
source venv/Scripts/activate

# Start the orchestrator
python orchestrator.py
```

You should see:

```
============================================================
AI EMPLOYEE - BRONZE TIER
Personal AI Employee System
============================================================

Vault Path: D:\...\Vault

Starting watchers...

[FILE WATCHER] Started watching: ...\Needs_Action
[APPROVAL WATCHER] Started watching: ...\Approved
[ORCHESTRATOR] Dashboard updated: ...\Dashboard.md

============================================================
SYSTEM READY
============================================================

Watchers are now monitoring:
  - Needs_Action/ (for new tasks)
  - Approved/ (for approved plans)

Press Ctrl+C to stop
```

---

## Complete Workflow Test

### Step 1: Create a New Task

```bash
echo "# Test Task

## Description
Test the complete AI Employee workflow.

## Requirements
- Verify file detection
- Verify plan generation
- Verify approval process

## Expected Output
Complete workflow from start to finish.
" > Vault/Needs_Action/My_Test_Task.md
```

### Step 2: Verify Plan Creation

Wait 2-3 seconds, then check:

```bash
ls Vault/Pending_Approval/
```

You should see: `PLAN_My_Test_Task.md`

### Step 3: Review the Plan

```bash
cat Vault/Pending_Approval/PLAN_My_Test_Task.md
```

### Step 4: Approve the Plan

```bash
mv Vault/Pending_Approval/PLAN_My_Test_Task.md Vault/Approved/
```

### Step 5: Verify Completion

Wait 2-3 seconds, then check:

```bash
ls Vault/Done/
```

You should see: `PLAN_My_Test_Task.md` with completion metadata

### Step 6: Check Logs

```bash
cat Vault/Logs/log.json
```

You should see events:
- `system_start`
- `plan_created`
- `task_completed`

### Step 7: View Dashboard

```bash
cat Vault/Dashboard.md
```

Shows real-time system status with task counts.

---

## Generate CEO Briefing

### Manual Briefing Generation

```bash
source venv/Scripts/activate
python -c "
import sys
sys.path.insert(0, 'scripts')
from briefing_generator import save_briefing
import os
vault_path = os.path.join(os.getcwd(), 'Vault')
save_briefing(vault_path)
"
```

### View Briefing

```bash
ls -lt Vault/Briefings/ | head -5
cat Vault/Briefings/Briefing_*.md
```

---

## Stop the System

Press `Ctrl+C` in the terminal running the orchestrator.

The system will:
1. Stop all watchers gracefully
2. Generate a final briefing
3. Log the shutdown
4. Exit cleanly

---

## Verification Checklist

- [x] File watcher detects new tasks
- [x] Planner creates structured plans
- [x] Plans moved to Pending_Approval
- [x] Approval watcher detects approved plans
- [x] Completed tasks moved to Done
- [x] All events logged to JSON
- [x] Dashboard updates automatically
- [x] CEO briefings generated successfully
- [x] System starts and stops cleanly

---

## Current System Status

**Tasks Completed:** 2
**Tasks Pending:** 0
**Tasks Needing Action:** 4
**Briefings Generated:** 2
**System Status:** 🟢 OPERATIONAL

---

## Troubleshooting

### Issue: Plans not being created

**Solution:** Ensure the orchestrator is running and file names end with `.md`

### Issue: Approved tasks not moving to Done

**Solution:** Verify the approval watcher is running (check orchestrator output)

### Issue: Logs not updating

**Solution:** Check file permissions on `Vault/Logs/log.json`

---

## File Naming Conventions

- Task files: `Task_Name.md`
- Plan files: `PLAN_Task_Name.md`
- Briefing files: `Briefing_YYYYMMDD_HHMMSS.md`
- Log file: `log.json`

---

**System tested and verified on:** 2026-02-16
**All components working:** ✅
