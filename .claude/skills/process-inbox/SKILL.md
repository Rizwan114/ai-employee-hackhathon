# Skill: Process Inbox

## Description
Scans `Vault/Needs_Action/` for unprocessed items, analyzes each one, and takes appropriate action — creating plans, drafting responses, or escalating for approval.

## Trigger
User invokes `/process-inbox`

## Steps

1. **List items** in `Vault/Needs_Action/`. If empty, report "No items to process" and stop.

2. **For each item**, read the file and its frontmatter metadata.

3. **Analyze the content** to determine the appropriate action:
   - If it's a **question or request** → draft a response and place it in `Vault/Plans/`.
   - If it's a **task** → create a plan file in `Vault/Plans/` with steps to complete it.
   - If it **requires human approval** (per `Vault/Company_Handbook.md` thresholds) → move it to `Vault/Pending_Approval/` with a note explaining what approval is needed.
   - If it's **informational** → summarize it and move to `Vault/Done/`.

4. **Update the frontmatter** `status` field to reflect the new state (`planned`, `pending_approval`, or `done`).

5. **Log the action** to `Vault/Logs/YYYY-MM-DD.json` with:
   ```json
   {
     "timestamp": "ISO-8601",
     "action": "Processed inbox item",
     "source": "filename",
     "result": "action taken",
     "agent": "claude-code"
   }
   ```

6. **Run `/update-dashboard`** to refresh the Dashboard.

## Rules
- Always read `Vault/Company_Handbook.md` before deciding on actions to respect approval thresholds.
- Never delete original files — move them.
- Preserve all original content when creating plans.
