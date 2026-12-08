# update_change

Advances or annotates a ServiceNow change request from Ansible Automation Platform (AAP) during a workflow.

The role authenticates via `get_oauth_token`, finds the change by number and `chg_model`, then applies one of three update paths: move to implement (with `work_start` and an AAP deep-link), move to review (with an automated note), or write custom work notes only.

## Behaviour

- **Implement** — sets `work_start` (local now by default; leaves an existing timestamp alone), stores the AAP workflow/job URL, writes a work note with the actor and AAP job URLs, and moves the change to implement.
- **Already Implement** — skips implement updates when the change is already in that state (safe re-runs).
- **Review** — moves the change to review and writes the review work note; does not set `work_start`.
- **Notes** — writes caller-supplied work notes without changing state or `work_start`.
- **Already Closed / Canceled** — fails; those records cannot be updated.
- **Report** — prints (and publishes via `set_stats`) the change number, state, update path, work start, and AAP URL.

## Usage

Typically run after `query_change` (and before `close_change`) in a workflow. Pass the change number, `chg_model`, and the update path for the run (`implement`, `review`, or `notes`).
