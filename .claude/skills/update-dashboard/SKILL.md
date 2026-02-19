# Skill: Update Dashboard

## Description
Scans all vault folders and updates `Vault/Dashboard.md` with current counts, recent activity, and alerts.

## Trigger
User invokes `/update-dashboard`

## Steps

1. **Count items** in each vault folder:
   - `Inbox/` (exclude `.processed` subfolder)
   - `Needs_Action/`
   - `Pending_Approval/`
   - `Plans/`
   - `Approved/`
   - `Done/`
   - `Rejected/`

2. **Read today's log** from `Vault/Logs/YYYY-MM-DD.json` (using today's date). Extract the last 10 entries for the Recent Activity section.

3. **List pending items** from `Needs_Action/` and `Pending_Approval/` for the Pending Items section.

4. **Check for alerts**: items with `P1_` prefix or `priority: P1` in frontmatter should appear in the Alerts section.

5. **Rewrite `Vault/Dashboard.md`** with the updated data. Use this structure:

   ```markdown
   # AI Employee Dashboard

   > Last updated: YYYY-MM-DD HH:MM UTC

   ## Status
   | Area | Status |
   |------|--------|
   | Inbox | X items |
   | Needs Action | X items |
   | Pending Approval | X items |
   | In Progress | X items |
   | Done (today) | X items |

   ## Recent Activity
   - [timestamp] action — result

   ## Pending Items
   - filename — status

   ## Quick Stats
   - **Total tasks processed (all time):** X
   - **Tasks completed today:** X
   - **Approval queue depth:** X
   - **Active watchers:** filesystem

   ## Alerts
   - alert details or _No alerts._
   ```

6. **Log the action** to `Vault/Logs/YYYY-MM-DD.json`.

## Rules
- Always use UTC timestamps.
- If a log file doesn't exist or is empty, show "No recent activity."
- Count files only (not subdirectories).
