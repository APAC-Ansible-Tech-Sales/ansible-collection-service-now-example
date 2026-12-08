<!-- DOCSIBLE START -->

# 📃 Collection overview

**Namespace**: adoption_architects

**Name**: service_now

**Version**: 1.0.3

**Authors**:

- Phil White (github.com/phwhite-redhat)

## Description

Collection for automating Service Now



## Roles

### [close_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/close_change)

### [create_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/create_change)

### [get_oauth_token](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/get_oauth_token)

### [query_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/query_change)

### [update_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/update_change)

## Roles vars

# [close_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/close_change)
## close_change Description:
Close a ServiceNow change request with a caller-supplied close_code.




<details>
<summary><b>🧩 close_change Argument Specifications in meta/argument_specs</b></summary>

#### Key: main
**Description**: ['Resolves a change by number and chg_model, then closes it.', 'Requires close_code of successful, successful_issues, or unsuccessful.', 'Sets work_end to the current time in close_change_local_tz and writes close notes that include AAP job links.', 'Fails when the change is already Closed or Canceled.', 'Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.', 'Requires the CONTROLLER_HOST environment variable and awx_job_id.']


  - **servicenow_instance**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow instance URL.
  
  
  
  

  - **servicenow_client_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client ID used by the get_oauth_token dependency.
  
  
  
  

  - **servicenow_client_secret**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client secret used by the get_oauth_token dependency.
  
  
  
  

  - **awx_job_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Current job ID. Injected by automation controller as awx_job_id.
  
  
  
  

  - **awx_workflow_job_id**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Current workflow job ID when launched from a workflow. Injected by automation controller.
  
  
  
  

  - **awx_user_first_name**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: First name of the controller user who started the job. Injected by automation controller; unavailable for callback/scheduled jobs The user must exist in ServiceNow as a user with the same first.
  
  
  
  

  - **awx_user_last_name**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Last name of the controller user who started the job. Injected by automation controller; unavailable for callback/scheduled jobs The user must exist in ServiceNow as a user with the same last name.
  
  
  
  

  - **change_record**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change request number to close (for example CHG0030008).
  
  
  
  

  - **chg_model**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow change model used only to select the correct record when duplicate numbers exist. Must be one of standard, normal, or emergency.
  
  
      - **Choices**:
    
          - standard
    
          - normal
    
          - emergency
    
  
  
  

  - **close_code**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Closure outcome. Must be one of successful, successful_issues, or unsuccessful.
  
  
  
  

  - **close_change_local_tz**
    - **Required**: False
    - **Type**: str
    - **Default**: Pacific/Auckland
  
    - **Description**: Timezone used when writing work_end.
  
  
  
  

  - **close_change_datetime_fmt**
    - **Required**: False
    - **Type**: str
    - **Default**: %Y-%m-%d %H:%M:%S
  
    - **Description**: Datetime format used for work_end.
  
  
  
  

  - **hide_logs**
    - **Required**: False
    - **Type**: bool
    - **Default**: True
  
    - **Description**: When true, suppress task logs that may contain tokens or change payloads.
  
  
  
  



</details>


### close_change Defaults

**These are static variables with lower priority**

#### close_change File: [defaults/main.yml](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/close_change/defaults/main.yml)

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L3)   | bool   | `True` |    
| [close_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L6)   | str   | `%Y-%m-%d %H:%M:%S` |    
| [close_change_local_tz](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L9)   | str   | `Pacific/Auckland` |    
| [close_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L12)   | list   | `[]` |    
| [close_change_allowed_chg_models.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L13)   | str   | `standard` |    
| [close_change_allowed_chg_models.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L14)   | str   | `normal` |    
| [close_change_allowed_chg_models.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L15)   | str   | `emergency` |    
| [close_change_allowed_close_codes](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L18)   | list   | `[]` |    
| [close_change_allowed_close_codes.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L19)   | str   | `successful` |    
| [close_change_allowed_close_codes.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L20)   | str   | `successful_issues` |    
| [close_change_allowed_close_codes.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L21)   | str   | `unsuccessful` |    
| [close_change_notes_by_code](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L24)   | dict   | `{}` |    
| [close_change_notes_by_code.successful](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L25)   | str   | `Change completed successfully via AAP Job.` |    
| [close_change_notes_by_code.successful_issues](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L26)   | str   | `Change completed with issues via AAP Job.` |    
| [close_change_notes_by_code.unsuccessful](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L27)   | str   | `Change completed unsuccessfully via AAP Job.` |    
| [close_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L30)   | list   | `[]` |    
| [close_change_fail_states.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L31)   | str   | `closed` |    
| [close_change_fail_states.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L32)   | str   | `canceled` |    




# [create_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/create_change)
## create_change Description:
Open or reuse a ServiceNow change request from Ansible Automation Platform.




<details>
<summary><b>🧩 create_change Argument Specifications in meta/argument_specs</b></summary>

#### Key: main
**Description**: ['Validates inputs, plans a UTC maintenance window in local time zone policy terms, then either reuses an existing change number or creates a new change request.', 'When existing_change_record is set, the role looks up that change by number and chg_model and updates it to match the current variables only while it remains New; otherwise it opens a new change request.', 'If an existing change is in Assess, Authorize, Scheduled, Implement, or Review, the role skips updates and succeeds.', 'If an existing change is Closed or Canceled, the role fails.', 'Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.', 'Requires the CONTROLLER_HOST environment variable (AAP controller base URL used to build job deep-links), normally set with an AAP credential.']


  - **servicenow_instance**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow instance URL.
  
  
  
  

  - **servicenow_client_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client ID used by the get_oauth_token dependency.
  
  
  
  

  - **servicenow_client_secret**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client secret used by the get_oauth_token dependency.
  
  
  
  

  - **awx_job_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Current job ID. Injected by automation controller as awx_job_id.
  
  
  
  

  - **awx_job_launch_type**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: How the job was started (manual, relaunch, scheduled, etc.). Injected by the user. Relaunch without an existing change number fails.
  
  
  
  

  - **awx_user_first_name**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: First name of the controller user who started the job. Injected by automation controller; unavailable for callback/scheduled jobs The user must exist in ServiceNow as a user with the same first.
  
  
  
  

  - **awx_user_last_name**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Last name of the controller user who started the job. Injected by automation controller; unavailable for callback/scheduled jobs The user must exist in ServiceNow as a user with the same last name.
  
  
  
  

  - **existing_change_record**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Existing CHG number to reuse instead of creating a new record.
  
  
  
  

  - **custom_start_date**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Optional local start time (Pacific/Auckland), format YYYY-MM-DD HH:MM:SS.
  
  
  
  

  - **custom_end_date**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Optional local end time (Pacific/Auckland), format YYYY-MM-DD HH:MM:SS.
  
  
  
  

  - **change_window_minutes**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Duration in minutes used only when custom_end_date is omitted.
  
  
  
  

  - **change_window_start**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Earliest allowed local time (HH:MM:SS).
  
  
  
  

  - **change_window_end**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Latest allowed local time (HH:MM:SS).
  
  
  
  

  - **change_window_days**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Allowed ISO weekdays as space-separated 1-7 values.
  
  
  
  

  - **chg_model**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow change model. Must be one of standard, normal, or emergency.
  
  
      - **Choices**:
    
          - standard
    
          - normal
    
          - emergency
    
  
  
  

  - **assignment_group**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Assignment group for the change request.
  
  
  
  

  - **business_service**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Business service linked to the change.
  
  
  
  

  - **cmdb_ci**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Configuration item linked to the change.
  
  
  
  

  - **priority**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change priority label for servicenow.itsm (critical, high, moderate, low), not a numeric choice value.
  
  
  
  

  - **risk**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change risk label for servicenow.itsm (high, moderate, low), not a numeric choice value.
  
  
  
  

  - **impact**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change impact label for servicenow.itsm (high, medium, low), not a numeric choice value.
  
  
  
  

  - **short_description**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change short description.
  
  
  
  

  - **description**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change description.
  
  
  
  

  - **justification**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change justification.
  
  
  
  

  - **implementation_plan**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Implementation plan.
  
  
  
  

  - **risk_impact_analysis**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Risk and impact analysis.
  
  
  
  

  - **test_plan**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Test plan.
  
  
  
  

  - **backout_plan**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Backout plan.
  
  
  
  

  - **u_outage_required**
    - **Required**: True
    - **Type**: bool
    - **Default**: none
  
    - **Description**: Whether an outage is required.
  
  
  
  

  - **u_technical_approval_required**
    - **Required**: True
    - **Type**: bool
    - **Default**: none
  
    - **Description**: Whether technical approval is required.
  
  
  
  

  - **u_cab_required**
    - **Required**: True
    - **Type**: bool
    - **Default**: none
  
    - **Description**: Whether CAB approval is required for the change.
  
  
  
  

  - **create_change_local_tz**
    - **Required**: False
    - **Type**: str
    - **Default**: Pacific/Auckland
  
    - **Description**: Timezone used when interpreting custom_*_date values and validating the change window.
  
  
  
  

  - **create_change_datetime_fmt**
    - **Required**: False
    - **Type**: str
    - **Default**: %Y-%m-%d %H:%M:%S
  
    - **Description**: Datetime format used for ServiceNow start/end fields.
  
  
  
  

  - **create_change_number_pattern**
    - **Required**: False
    - **Type**: str
    - **Default**: ^CHG[0-9]{7}$
  
    - **Description**: Regex used to validate existing_change_record when supplied.
  
  
  
  

  - **hide_logs**
    - **Required**: False
    - **Type**: bool
    - **Default**: True
  
    - **Description**: When true, suppress task logs that may contain tokens or change payloads.
  
  
  
  



</details>


### create_change Defaults

**These are static variables with lower priority**

#### create_change File: [defaults/main.yml](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/create_change/defaults/main.yml)

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L3)   | bool   | `True` |    
| [create_change_local_tz](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L6)   | str   | `Pacific/Auckland` |    
| [create_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L9)   | str   | `%Y-%m-%d %H:%M:%S` |    
| [create_change_number_pattern](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L12)   | str   | `^CHG[0-9]{7}$` |    
| [create_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L15)   | list   | `[]` |    
| [create_change_allowed_chg_models.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L16)   | str   | `standard` |    
| [create_change_allowed_chg_models.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L17)   | str   | `normal` |    
| [create_change_allowed_chg_models.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L18)   | str   | `emergency` |    
| [create_change_skip_update_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L22)   | list   | `[]` |    
| [create_change_skip_update_states.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L23)   | str   | `assess` |    
| [create_change_skip_update_states.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L24)   | str   | `authorize` |    
| [create_change_skip_update_states.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L25)   | str   | `scheduled` |    
| [create_change_skip_update_states.3](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L26)   | str   | `implement` |    
| [create_change_skip_update_states.4](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L27)   | str   | `review` |    
| [create_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L30)   | list   | `[]` |    
| [create_change_fail_states.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L31)   | str   | `closed` |    
| [create_change_fail_states.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L32)   | str   | `canceled` |    




# [get_oauth_token](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/get_oauth_token)
## get_oauth_token Description:
Service Now Automation




<details>
<summary><b>🧩 get_oauth_token Argument Specifications in meta/argument_specs</b></summary>

#### Key: main
**Description**: Get an access token for the ServiceNow instance.


  - **servicenow_instance**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: The URL of the ServiceNow instance.
  
  
  
  

  - **servicenow_client_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: The client ID of the ServiceNow application.
  
  
  
  

  - **servicenow_client_secret**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: The client secret of the ServiceNow application.
  
  
  
  

  - **hide_logs**
    - **Required**: False
    - **Type**: bool
    - **Default**: True
  
    - **Description**: When true, suppress task logs that may contain secrets.
  
  
  
  



</details>


### get_oauth_token Defaults

**These are static variables with lower priority**

#### get_oauth_token File: [defaults/main.yml](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/get_oauth_token/defaults/main.yml)

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/get_oauth_token/defaults/main.yml#L2)   | bool   | `True` |    




# [query_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/query_change)
## query_change Description:
Query a ServiceNow change until it reaches a desired state and is within its change window.




<details>
<summary><b>🧩 query_change Argument Specifications in meta/argument_specs</b></summary>

#### Key: main
**Description**: ['Looks up changes by number, selects the record whose type matches chg_model (so inactive/closed duplicates are still found), then queries by sys_id until it reaches desired_state (scheduled, implement, or review), or until retries are exhausted.', 'Fails immediately once the change is Closed or Canceled.', 'After the desired state is reached, confirms the current UTC time falls within the change record start_date and end_date window.', 'Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.']


  - **servicenow_instance**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow instance URL.
  
  
  
  

  - **servicenow_client_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client ID used by the get_oauth_token dependency.
  
  
  
  

  - **servicenow_client_secret**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client secret used by the get_oauth_token dependency.
  
  
  
  

  - **change_record**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change request number to query (for example CHG0030008).
  
  
  
  

  - **chg_model**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow change model used to select the correct record when duplicate numbers exist. Must be one of standard, normal, or emergency.
  
  
      - **Choices**:
    
          - standard
    
          - normal
    
          - emergency
    
  
  
  

  - **desired_state**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Target change state to wait for. Must be one of scheduled, implement, or review (servicenow.itsm labels).
  
  
  
  

  - **query_change_retries**
    - **Required**: False
    - **Type**: int
    - **Default**: 3
  
    - **Description**: How many times to query ServiceNow before giving up.
  
  
  
  

  - **query_change_delay**
    - **Required**: False
    - **Type**: int
    - **Default**: 8
  
    - **Description**: Seconds to wait between query attempts.
  
  
  
  

  - **query_change_datetime_fmt**
    - **Required**: False
    - **Type**: str
    - **Default**: %Y-%m-%d %H:%M:%S
  
    - **Description**: Datetime format used for ServiceNow start/end fields and the window check.
  
  
  
  

  - **hide_logs**
    - **Required**: False
    - **Type**: bool
    - **Default**: True
  
    - **Description**: When true, suppress task logs that may contain tokens or change payloads.
  
  
  
  



</details>


### query_change Defaults

**These are static variables with lower priority**

#### query_change File: [defaults/main.yml](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/query_change/defaults/main.yml)

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L3)   | bool   | `True` |    
| [query_change_retries](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L6)   | int   | `3` |    
| [query_change_delay](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L7)   | int   | `8` |    
| [query_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L10)   | str   | `%Y-%m-%d %H:%M:%S` |    
| [query_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L13)   | list   | `[]` |    
| [query_change_allowed_chg_models.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L14)   | str   | `standard` |    
| [query_change_allowed_chg_models.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L15)   | str   | `normal` |    
| [query_change_allowed_chg_models.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L16)   | str   | `emergency` |    
| [query_change_allowed_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L19)   | list   | `[]` |    
| [query_change_allowed_states.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L20)   | str   | `scheduled` |    
| [query_change_allowed_states.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L21)   | str   | `implement` |    
| [query_change_allowed_states.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L22)   | str   | `review` |    
| [query_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L25)   | list   | `[]` |    
| [query_change_fail_states.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L26)   | str   | `closed` |    
| [query_change_fail_states.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L27)   | str   | `canceled` |    




# [update_change](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/update_change)
## update_change Description:
Update a ServiceNow change request work_start or work notes.




<details>
<summary><b>🧩 update_change Argument Specifications in meta/argument_specs</b></summary>

#### Key: main
**Description**: ['Resolves a change by number and chg_model, then either moves it to implement with work_start, moves it to review with an automated note, or writes custom work notes only.', 'When work_notes is set, the role updates notes and skips implement/review.', 'When update_type is implement, work_start_time defaults to the current time in update_change_local_tz, the change state is set to implement, u_devops_tool_url is set to the AAP workflow URL (or job URL), and a work note records the actor plus AAP job and workflow URLs.', 'If the change is already in implement, implement updates are skipped.', 'When update_type is review, the change is moved to review and update_change_review_note is written as a work note. work_start is not set.', 'When update_type is notes, only work_notes is written.', 'work_start on the record is not overwritten if it is already populated.', 'Fails when the change is Closed or Canceled.', 'Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.', 'Requires CONTROLLER_HOST, awx_job_id, awx_user_first_name, and awx_user_last_name when update_type is implement.']


  - **servicenow_instance**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow instance URL.
  
  
  
  

  - **servicenow_client_id**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client ID used by the get_oauth_token dependency.
  
  
  
  

  - **servicenow_client_secret**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: OAuth client secret used by the get_oauth_token dependency.
  
  
  
  

  - **awx_job_id**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Current job ID. Injected by automation controller as awx_job_id. Required when update_type is implement.
  
  
  
  

  - **awx_workflow_job_id**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Current workflow job ID when launched from a workflow. Injected by automation controller. Used to build the preferred workflow deep-link.
  
  
  
  

  - **awx_user_first_name**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: First name of the controller user who started the job. Injected by automation controller. Required when update_type is implement.
  
  
  
  

  - **awx_user_last_name**
    - **Required**: False
    - **Type**: str
    - **Default**: none
  
    - **Description**: Last name of the controller user who started the job. Injected by automation controller. Required when update_type is implement.
  
  
  
  

  - **change_record**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Change request number to update (for example CHG0030008).
  
  
  
  

  - **chg_model**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: ServiceNow change model used only to select the correct record when duplicate numbers exist. Must be one of standard, normal, or emergency. The role does not update this field.
  
  
      - **Choices**:
    
          - standard
    
          - normal
    
          - emergency
    
  
  
  

  - **update_type**
    - **Required**: True
    - **Type**: str
    - **Default**: none
  
    - **Description**: Target path. Use implement to set work_start and move to implement, or review to move to review with update_change_review_note. Or notes to write work notes only.
  
  
  
  

  - **work_start_time**
    - **Required**: False
    - **Type**: str
    - **Default**: 
  
    - **Description**: Local datetime for work_start (YYYY-MM-DD HH:MM:SS) in update_change_local_tz. When empty, the current time in that timezone is used. Only used when update_type is implement.
  
  
  
  

  - **work_notes**
    - **Required**: False
    - **Type**: str
    - **Default**: 
  
    - **Description**: When set, write these work notes and skip implement/review state updates.
  
  
  
  

  - **update_change_review_note**
    - **Required**: False
    - **Type**: str
    - **Default**: Ready for review
  
    - **Description**: Work note written when update_type is review.
  
  
  
  

  - **update_change_local_tz**
    - **Required**: False
    - **Type**: str
    - **Default**: Pacific/Auckland
  
    - **Description**: Timezone used when work_start_time defaults to now.
  
  
  
  

  - **update_change_datetime_fmt**
    - **Required**: False
    - **Type**: str
    - **Default**: %Y-%m-%d %H:%M:%S
  
    - **Description**: Datetime format used for work_start_time.
  
  
  
  

  - **hide_logs**
    - **Required**: False
    - **Type**: bool
    - **Default**: True
  
    - **Description**: When true, suppress task logs that may contain tokens or change payloads.
  
  
  
  



</details>


### update_change Defaults

**These are static variables with lower priority**

#### update_change File: [defaults/main.yml](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/tree/main/roles/update_change/defaults/main.yml)

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L3)   | bool   | `True` |    
| [update_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L6)   | str   | `%Y-%m-%d %H:%M:%S` |    
| [update_change_local_tz](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L9)   | str   | `Pacific/Auckland` |    
| [update_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L12)   | list   | `[]` |    
| [update_change_allowed_chg_models.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L13)   | str   | `standard` |    
| [update_change_allowed_chg_models.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L14)   | str   | `normal` |    
| [update_change_allowed_chg_models.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L15)   | str   | `emergency` |    
| [update_change_allowed_update_types](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L17)   | list   | `[]` |    
| [update_change_allowed_update_types.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L18)   | str   | `implement` |    
| [update_change_allowed_update_types.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L19)   | str   | `review` |    
| [update_change_allowed_update_types.2](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L20)   | str   | `notes` |    
| [update_change_review_note](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L23)   | str   | `Ready for review` |    
| [work_start_time](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L27)   | str   |  |    
| [work_notes](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L30)   | str   |  |    
| [update_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L33)   | list   | `[]` |    
| [update_change_fail_states.0](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L34)   | str   | `closed` |    
| [update_change_fail_states.1](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L35)   | str   | `canceled` |    




## Metadata

- **Repository**: [Repository](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example)

- **Documentation**: [Documentation](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example)

- **Homepage**: [Homepage](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example)


<!-- DOCSIBLE END -->
