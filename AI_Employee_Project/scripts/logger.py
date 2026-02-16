"""
Logger Module
Handles logging of all system events to JSON file.
"""

import os
import json
from datetime import datetime


def get_log_file_path(vault_path):
    """Get the path to the log file."""
    logs_dir = os.path.join(vault_path, "Logs")
    return os.path.join(logs_dir, "log.json")


def log_event(event_type, event_data):
    """
    Log an event to the log file.

    Args:
        event_type: Type of event (e.g., 'plan_created', 'task_completed', 'error')
        event_data: Dictionary containing event details
    """

    # Get vault path from environment or use default
    vault_path = os.environ.get('VAULT_PATH', os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Vault'))
    log_file = get_log_file_path(vault_path)

    # Create log entry
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "event_type": event_type,
        "data": event_data
    }

    # Read existing logs
    logs = []
    if os.path.exists(log_file):
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                logs = json.load(f)
        except json.JSONDecodeError:
            logs = []

    # Append new log
    logs.append(log_entry)

    # Write back to file
    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(logs, f, indent=2, ensure_ascii=False)

    print(f"[LOGGER] Event logged: {event_type}")


def get_logs(vault_path, event_type=None, limit=None):
    """
    Retrieve logs from the log file.

    Args:
        vault_path: Path to the vault
        event_type: Filter by event type (optional)
        limit: Maximum number of logs to return (optional)

    Returns:
        List of log entries
    """
    log_file = get_log_file_path(vault_path)

    if not os.path.exists(log_file):
        return []

    with open(log_file, 'r', encoding='utf-8') as f:
        logs = json.load(f)

    # Filter by event type if specified
    if event_type:
        logs = [log for log in logs if log.get('event_type') == event_type]

    # Apply limit if specified
    if limit:
        logs = logs[-limit:]

    return logs


def clear_logs(vault_path):
    """Clear all logs."""
    log_file = get_log_file_path(vault_path)

    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump([], f)

    print("[LOGGER] Logs cleared")
