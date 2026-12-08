# close_change

Closes a ServiceNow change request from Ansible Automation Platform (AAP) after work is finished.

The role authenticates via `get_oauth_token`, finds the change by number and `chg_model`, builds AAP job deep-links, sets `work_end`, and closes the record with a caller-supplied outcome. Close notes include who triggered the run and links back to the AAP job (and workflow job when present).

## Behaviour

- **Successful** — closes with a successful outcome.
- **Successful with issues** — closes acknowledging issues during the change.
- **Unsuccessful** — closes as unsuccessful.
- **Already Closed / Canceled** — fails; those records cannot be closed again.
- **Report** — prints (and publishes via `set_stats`) the change number, close code, work end, and ServiceNow link.

## Usage

Typically run at the end of a workflow after `create_change` / `query_change` / `update_change`. Pass the change number, `chg_model`, and the close outcome for the run.
