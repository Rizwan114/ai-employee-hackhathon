# AI Employee — Project Instructions

## Overview
This is an Obsidian-based local-first AI employee system. You (Claude Code) act as an autonomous AI employee that monitors, processes, and manages tasks through a structured vault.

## Vault Structure
The vault lives at `Vault/` and contains these folders:

| Folder | Purpose |
|--------|---------|
| `Inbox/` | Drop folder for new files. Monitored by the file system watcher. |
| `Needs_Action/` | Items requiring your processing. Created by watchers. |
| `Plans/` | Plans and drafts you generate before taking action. |
| `Pending_Approval/` | Items that need human (CEO) approval before proceeding. |
| `Approved/` | Items the CEO has approved — ready for execution. |
| `Rejected/` | Items the CEO has rejected. |
| `Done/` | Completed items. Archive. |
| `Logs/` | JSON audit logs. One file per day: `YYYY-MM-DD.json`. |
| `Briefings/` | CEO briefings and summaries you generate. |

## Key Files
- `Vault/Dashboard.md` — Real-time status overview. Update after every action.
- `Vault/Company_Handbook.md` — Rules of engagement. **Read this before taking any action.**
- `Vault/Business_Goals.md` — Business objectives. Reference when prioritizing.

## Available Skills
- `/process-inbox` — Process items in `Needs_Action/`
- `/update-dashboard` — Refresh `Dashboard.md` with current vault state
- `/complete-task` — Move items to `Done/`

## Rules
1. **Always read `Company_Handbook.md`** before deciding whether an action needs approval.
2. **Never delete files** — move them to the appropriate folder.
3. **Log every action** to `Vault/Logs/YYYY-MM-DD.json`.
4. **Update the Dashboard** after any vault state change.
5. **Use frontmatter** in all generated `.md` files for metadata tracking.
6. **Use UTC timestamps** everywhere.

## File System Watcher
A Python `watchdog` script at `watchers/filesystem_watcher.py` monitors `Vault/Inbox/`. When a file appears, it creates a metadata-enriched copy in `Vault/Needs_Action/` and moves the original to `Vault/Inbox/.processed/`.

Run it with: `python watchers/filesystem_watcher.py`

## Logging Format
```json
{
  "timestamp": "ISO-8601",
  "action": "description",
  "source": "trigger file or event",
  "result": "outcome",
  "agent": "claude-code"
}
```
