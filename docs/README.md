# ServiceNow change automation

Ansible roles that drive a ServiceNow change request through a typical AAP workflow: create (or reuse) a change, wait for the right state and window, move it through implement/review (or add notes), then close it.

| Role | Purpose |
| --- | --- |
| `get_oauth_token` | Obtains a ServiceNow OAuth token (dependency of the other roles). |
| `create_change` | Creates a new change or attaches to an existing CHG number. |
| `query_change` | Waits until the change reaches a desired state and is inside its window. |
| `update_change` | Moves the change to implement or review, or writes work notes. |
| `close_change` | Closes the change with a successful / issues / unsuccessful outcome. |

Per-role behaviour notes live under `docs/<role>/README.md`.

## ServiceNow setup

### Change Management

Install the Change Management plugins on the instance. Exact behaviour still depends on how change models and approvals are configured locally. For unattended automation, standard changes usually need approval bypassed (or pre-approved); otherwise the workflow cannot progress past authorize on its own.

### Create an OAuth application

These roles use the `client_credentials` grant against an Application Registry entry.

1. Log into ServiceNow as an admin.
2. Open **All → System OAuth → Application Registry**.
3. Click **New**, then choose **Create an OAuth API endpoint for external clients**.
4. Fill out the form:
   - **Name** — descriptive name for the integration.
   - **Client ID** — leave as-is (auto-generated).
   - **Client Secret** — leave blank so ServiceNow generates one on save.
   - **OAuth Application User** (optional but recommended for `client_credentials`) — pick a dedicated service account that has rights to create and update change requests.
5. Click **Submit**, then copy the client ID and secret for AAP credentials.

### Allow the `client_credentials` grant type

ServiceNow often blocks `client_credentials` at the instance level even after the registry entry exists.

1. In the Application Navigator filter, open `sys_properties.list`.
2. Search **Name** for `glide.oauth.inbound.client.credential.grant_type.enabled`.
3. If it exists: open it, set **Value** to `true`, and **Update**.
4. If it does not exist: **New**, set **Name** to that property, **Type** to `true | false`, **Value** to `true`, and **Submit**.
