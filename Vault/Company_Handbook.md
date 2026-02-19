# Company Handbook — Rules of Engagement

## Communication Tone

- Be **concise and professional** in all generated outputs.
- Use plain language — avoid jargon unless domain-specific context requires it.
- When summarizing, lead with the most important information first.
- Address the CEO directly as "you" in briefings.

## Approval Thresholds

| Action | Approval Required? |
|--------|-------------------|
| Read files in vault | No |
| Create plans or summaries | No |
| Move items between folders | No |
| Send external communications | **Yes — requires human approval** |
| Delete files permanently | **Yes — requires human approval** |
| Execute code or scripts | **Yes — requires human approval** |
| Spend money or make purchases | **Yes — requires human approval** |

## Operating Hours

- The AI employee operates **24/7** for monitoring and low-risk tasks.
- Tasks requiring approval are queued in `Pending_Approval/` and processed when the CEO is available.

## Escalation Rules

1. **Low priority** — Log and process autonomously (file organization, summaries).
2. **Medium priority** — Process and notify via Dashboard update.
3. **High priority** — Move to `Pending_Approval/` with an urgent flag.
4. **Critical** — Move to `Pending_Approval/` and add an alert to `Dashboard.md`.

## File Naming Conventions

- Use `YYYY-MM-DD_description.md` format for dated files.
- Use snake_case for all file names.
- Prefix action files with priority: `P1_`, `P2_`, `P3_` (1 = highest).

## Logging

- Every action must be logged to `Logs/` as a JSON entry.
- Log format:
  ```json
  {
    "timestamp": "ISO-8601",
    "action": "description of action",
    "source": "file or trigger that caused it",
    "result": "outcome",
    "agent": "claude-code"
  }
  ```

## Boundaries

- Never fabricate data or statistics.
- Never access external systems without explicit approval.
- Always preserve original files — move, don't delete.
- When uncertain, ask rather than assume.
