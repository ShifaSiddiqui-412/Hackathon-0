# AI Employee - Bronze Tier

A complete file-based Personal AI Employee system using Python and Obsidian Vault structure.

## Overview

This system automates task management through a file-based workflow. Drop a task file into the `Needs_Action` folder, and the system automatically creates a plan, waits for your approval, and tracks completion.

## Features

- **Automated Planning**: Automatically generates plans for new tasks
- **File-Based Workflow**: No databases, just markdown files
- **Obsidian Compatible**: Works seamlessly with Obsidian vaults
- **Real-Time Monitoring**: Watches folders for changes
- **Comprehensive Logging**: All events logged to JSON
- **Daily Briefings**: Automatic status reports

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or download this repository**

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Verify folder structure**

The system will auto-create folders if missing, but the structure should be:

```
AI_Employee_Project/
├── Vault/
│   ├── Needs_Action/
│   ├── Plans/
│   ├── Pending_Approval/
│   ├── Approved/
│   ├── Done/
│   ├── Logs/
│   ├── Briefings/
│   └── Dashboard.md
├── scripts/
│   ├── file_watcher.py
│   ├── planner.py
│   ├── approval_watcher.py
│   ├── logger.py
│   └── briefing_generator.py
├── orchestrator.py
├── requirements.txt
└── README.md
```

## Usage

### Starting the System

Run the orchestrator:

```bash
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

### Adding a New Task

1. **Create a markdown file** in `Vault/Needs_Action/`

Example: `Vault/Needs_Action/Research_AI_Tools.md`

```markdown
# Research AI Tools

I need to research the top 5 AI tools for productivity in 2026.

Requirements:
- Focus on developer tools
- Include pricing information
- Compare features

Deadline: End of week
```

2. **The system automatically**:
   - Detects the new file
   - Creates a structured plan
   - Moves it to `Pending_Approval/`

3. **Review the plan** in `Vault/Pending_Approval/`

4. **Approve the plan** by moving it to `Vault/Approved/`

5. **The system automatically**:
   - Moves it to `Done/`
   - Logs the completion
   - Updates the dashboard

### Stopping the System

Press `Ctrl+C` in the terminal. The system will:
- Stop all watchers gracefully
- Generate a final briefing
- Log the shutdown

## Architecture

### System Flow

```
Needs_Action → Plan → Pending_Approval → Approved → Done
                                                      ↓
                                                    Logs
                                                      ↓
                                                  Briefings
```

### Components

#### 1. File Watcher (`scripts/file_watcher.py`)
- Monitors `Needs_Action/` folder
- Triggers plan creation for new tasks
- Uses watchdog library for real-time monitoring

#### 2. Planner (`scripts/planner.py`)
- Generates structured task plans
- Analyzes task complexity
- Creates markdown-formatted plans

#### 3. Approval Watcher (`scripts/approval_watcher.py`)
- Monitors `Approved/` folder
- Moves approved tasks to `Done/`
- Adds completion metadata

#### 4. Logger (`scripts/logger.py`)
- Logs all system events to JSON
- Provides event filtering and retrieval
- Stores logs in `Vault/Logs/log.json`

#### 5. Briefing Generator (`scripts/briefing_generator.py`)
- Generates daily status reports
- Summarizes completed tasks
- Provides recommendations

#### 6. Orchestrator (`orchestrator.py`)
- Main entry point
- Starts all watchers
- Updates dashboard
- Coordinates system shutdown

### Data Flow

1. **Task Creation**: User creates `.md` file in `Needs_Action/`
2. **Detection**: File watcher detects new file
3. **Planning**: Planner generates structured plan
4. **Approval Queue**: Plan moved to `Pending_Approval/`
5. **User Review**: User reviews and moves to `Approved/`
6. **Completion**: Approval watcher moves to `Done/`
7. **Logging**: All events logged to `Logs/log.json`
8. **Reporting**: Briefings generated on demand

## Testing the System

### Test 1: Basic Task Flow

1. Start the system:
```bash
python orchestrator.py
```

2. Create a test task:
```bash
echo "# Test Task\n\nThis is a test task." > Vault/Needs_Action/Test_Task.md
```

3. Check `Vault/Pending_Approval/` for the generated plan

4. Move the plan to approve it:
```bash
move Vault/Pending_Approval/PLAN_Test_Task.md Vault/Approved/
```

5. Check `Vault/Done/` for the completed task

6. Check `Vault/Logs/log.json` for event logs

### Test 2: Dashboard Updates

1. While system is running, check `Vault/Dashboard.md`
2. It should update every minute with current status

### Test 3: Briefing Generation

1. Stop the system with `Ctrl+C`
2. Check `Vault/Briefings/` for the generated briefing

## Configuration

### Environment Variables

- `VAULT_PATH`: Override default vault location (optional)

Example:
```bash
export VAULT_PATH=/path/to/custom/vault
python orchestrator.py
```

## Troubleshooting

### Issue: Watchers not detecting files

**Solution**: Ensure the folders exist and have proper permissions

### Issue: Import errors

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Files not moving between folders

**Solution**: Check file permissions and ensure no other process is locking the files

## File Naming Conventions

- Task files: `Task_Name.md`
- Plan files: `PLAN_Task_Name.md`
- Briefing files: `Briefing_YYYYMMDD_HHMMSS.md`
- Log file: `log.json`

## Best Practices

1. **Use descriptive task names**: Makes tracking easier
2. **Keep tasks focused**: One task per file
3. **Review plans before approving**: Ensure they meet your needs
4. **Check logs regularly**: Monitor system health
5. **Read briefings**: Stay updated on progress

## Limitations

- No external API integration (by design)
- File-based only (no database)
- Single vault support
- Manual approval required

## Future Enhancements (Beyond Bronze Tier)

- AI-powered plan generation
- Automated task execution
- Multi-vault support
- Web interface
- Email notifications
- Task scheduling

## License

This is a personal project for educational purposes.

## Support

For issues or questions, check the logs in `Vault/Logs/log.json` for detailed error information.

---

**Built with Python | Powered by Watchdog | Designed for Obsidian**
