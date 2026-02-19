# Skill: Complete Task

## Description
Moves a processed item to `Vault/Done/`, updates its metadata, and logs the completion.

## Trigger
User invokes `/complete-task <filename>` or `/complete-task` (processes all completed items).

## Steps

1. **If a filename is provided**, locate that specific file in `Vault/Needs_Action/`, `Vault/Plans/`, or `Vault/Approved/`.
   - If **no filename is provided**, scan `Vault/Approved/` for all items ready to be completed.

2. **For each item to complete**:

   a. Read the file content and frontmatter.

   b. Update the frontmatter:
      - Set `status: done`
      - Add `completed_at: ISO-8601 timestamp`

   c. Move the file to `Vault/Done/`.

   d. If there's a related plan in `Vault/Plans/`, move it to `Vault/Done/` as well (append `_plan` to the filename to avoid collisions).

3. **Log each completion** to `Vault/Logs/YYYY-MM-DD.json`:
   ```json
   {
     "timestamp": "ISO-8601",
     "action": "Completed task",
     "source": "filename",
     "result": "Moved to Done/",
     "agent": "claude-code"
   }
   ```

4. **Run `/update-dashboard`** to refresh the Dashboard.

## Rules
- Never delete files — only move them.
- If the file is not found, report the error and list available files the user might have meant.
- Preserve all original content and metadata.
