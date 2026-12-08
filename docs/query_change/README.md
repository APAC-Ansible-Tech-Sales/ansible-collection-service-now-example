# query_change

Waits for a ServiceNow change request to reach a desired state before implementation continues.

The role authenticates via `get_oauth_token`, finds the change by number and `chg_model` (so duplicate CHG numbers, including inactive closed ones, are disambiguated), then queries by `sys_id` until the state is `scheduled`, `implement`, or `review`. After that, it checks that the current UTC time falls inside the change window on the record.

## Behaviour

- **Desired state reached** — succeeds once the change matches `desired_state`, then validates the window.
- **Closed / Canceled** — fails immediately; those records cannot proceed.
- **Desired state not reached** — fails after the configured retries/delay.
- **Outside change window** — fails if now is before `start_date` or after `end_date`.
- **Report** — prints (and publishes via `set_stats`) the change number, state, conflict status, and window.

## Usage

Typically run after `create_change` in a workflow. Pass the change number (often from `set_stats` / `change_record`), the `chg_model` used to select the correct duplicate (`standard`, `normal`, or `emergency`), and the state you need before implementation.
