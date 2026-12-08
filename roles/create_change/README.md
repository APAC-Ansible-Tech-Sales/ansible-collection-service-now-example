<!-- DOCSIBLE START -->

# 📃 Role overview

## create_change

```
Role belongs to adoption_architects/service_now
Namespace - adoption_architects
Collection - service_now
Version - 1.0.3
Repository - https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example
```

Description: Open or reuse a ServiceNow change request from Ansible Automation Platform.






<details>
<summary><b>🧩 Argument Specifications in meta/argument_specs</b></summary>

#### Key: main

**Description**: 
- Validates inputs, plans a UTC maintenance window in local time zone policy terms, then either reuses an existing change number or creates a new change request.
- When existing_change_record is set, the role looks up that change by number and chg_model and updates it to match the current variables only while it remains New; otherwise it opens a new change request.
- If an existing change is in Assess, Authorize, Scheduled, Implement, or Review, the role skips updates and succeeds.
- If an existing change is Closed or Canceled, the role fails.
- Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.
- Requires the CONTROLLER_HOST environment variable (AAP controller base URL used to build job deep-links), normally set with an AAP credential.


**Options**:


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




### Defaults

**These are static variables with lower priority**

#### File: defaults/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L3)   | bool | `True` |    
| [create_change_local_tz](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L6)   | str | `Pacific/Auckland` |    
| [create_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L9)   | str | `%Y-%m-%d %H:%M:%S` |    
| [create_change_number_pattern](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L12)   | str | `^CHG[0-9]{7}$` |    
| [create_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L15)   | list | `[]` |    
| [create_change_allowed_chg_models.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L16)   | str | `standard` |    
| [create_change_allowed_chg_models.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L17)   | str | `normal` |    
| [create_change_allowed_chg_models.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L18)   | str | `emergency` |    
| [create_change_skip_update_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L22)   | list | `[]` |    
| [create_change_skip_update_states.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L23)   | str | `assess` |    
| [create_change_skip_update_states.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L24)   | str | `authorize` |    
| [create_change_skip_update_states.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L25)   | str | `scheduled` |    
| [create_change_skip_update_states.**3**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L26)   | str | `implement` |    
| [create_change_skip_update_states.**4**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L27)   | str | `review` |    
| [create_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L30)   | list | `[]` |    
| [create_change_fail_states.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L31)   | str | `closed` |    
| [create_change_fail_states.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/create_change/defaults/main.yml#L32)   | str | `canceled` |    





### Tasks


#### File: tasks/attach_existing.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Look up change requests by number | servicenow.itsm.change_request_info | False |
| Select the change matching chg_model | ansible.builtin.set_fact | False |
| Require exactly one usable change for the given number and model | ansible.builtin.assert | False |
| Capture existing change identifiers and current record | ansible.builtin.set_fact | False |
| Skip further updates when the existing change has progressed past New | block | True |
| Note that the existing change will not be updated | ansible.builtin.debug | False |
| Mark update path as skipped | ansible.builtin.set_fact | False |
| Allow updates when the existing change is still New | ansible.builtin.set_fact | True |

#### File: tasks/compose_request.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Assemble assignee and outage fields | ansible.builtin.set_fact | False |
| Require a two-part assignee name | ansible.builtin.assert | False |
| Publish job link stats to the workflow | ansible.builtin.set_stats | False |

#### File: tasks/controller_links.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Build controller deep-links | ansible.builtin.set_fact | False |

#### File: tasks/main.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Run preflight checks and select execution path | ansible.builtin.import_tasks | False |
| Resolve existing change request | ansible.builtin.import_tasks | True |
| Build controller deep-links | ansible.builtin.import_tasks | False |
| Plan maintenance window | ansible.builtin.import_tasks | True |
| Compose ServiceNow request payload | ansible.builtin.import_tasks | True |
| Update existing change request | ansible.builtin.import_tasks | True |
| Open a new change request | ansible.builtin.import_tasks | True |
| Report change record result | ansible.builtin.import_tasks | False |

#### File: tasks/open_change.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Create change request in ServiceNow | servicenow.itsm.change_request | False |
| Capture created change identifiers | ansible.builtin.set_fact | False |
| Assign change request owner | servicenow.itsm.change_request | False |

#### File: tasks/plan_window.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Derive UTC start of the change window | ansible.builtin.set_fact | False |
| Require window duration when no custom end date is provided | ansible.builtin.assert | True |
| Derive UTC end of the change window | ansible.builtin.set_fact | False |
| Score proposed bounds against the approved local window | ansible.builtin.set_fact | False |
| Refuse dates outside the approved local window | ansible.builtin.assert | False |

#### File: tasks/preflight.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Assert required inputs are defined and non-empty | ansible.builtin.assert | False |
| Require chg_model to be an allowed value | ansible.builtin.assert | False |
| Reject relaunches that omit an existing change number | ansible.builtin.fail | True |

#### File: tasks/report.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Normalize report fields | ansible.builtin.set_fact | False |
| Publish change report stats for workflow inheritance | ansible.builtin.set_stats | False |
| Show change report | ansible.builtin.debug | False |

#### File: tasks/update_existing.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Update existing change request fields | servicenow.itsm.change_request | False |
| Capture updated change state | ansible.builtin.set_fact | False |
| Assign change request owner | servicenow.itsm.change_request | False |




## Playbook

```yml
---
# Example exercise of create_change against a ServiceNow.
#
# Secrets are embedded for local testing only — do not commit or share this file.
# Requires CONTROLLER_HOST in the environment for job deep-links, e.g.:
#   CONTROLLER_HOST=https://controller.example.local ansible-playbook -i inventory test.yml
#
- name: Exercise create_change role
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    # --- ServiceNow OAuth ---
    servicenow_instance: https://dev498994.service-now.com
    servicenow_client_id: ""
    servicenow_client_secret: ''

    # --- AAP job context (normally injected by the controller) ---
    awx_job_id: "69"
    awx_job_launch_type: manual
    awx_user_first_name: Change
    awx_user_last_name: Manager

    # --- Optional schedule overrides (NZ local wall time) ---
    # Leave empty to start "now" (UTC) and end after change_window_minutes.
    custom_start_date: ""
    custom_end_date: ""
    change_window_minutes: "120"
    change_window_start: "00:00:00"
    change_window_end: "23:59:59"
    change_window_days: "1 2 3 4 5 6 7"

    # --- Set to a CHG####### to reuse instead of creating ---
    # existing_change_record: "CHG0030014"

    # --- Change request payload (adjust to values that exist in your instance) ---
    chg_model: normal
    assignment_group: Change Management
    business_service: IT Services
    cmdb_ci: "null"
    # servicenow.itsm expects labels, not numeric choice values
    priority: moderate
    risk: low
    impact: low
    short_description: "AAP create_change role example"
    description: >-
      Example change opened by roles/create_change/tests/test.yml
      to validate OAuth and change creation.
    justification: Validate ServiceNow automation from Ansible, for testing.
    implementation_plan: Run the create_change role and verify the CHG number.
    risk_impact_analysis: Low risk; non-production instance.
    test_plan: Confirm the change record exists and fields are populated.
    backout_plan: Cancel or delete the example change request.
    u_outage_required: true
    u_technical_approval_required: false
    u_cab_required: false

  roles:
    # get_oauth_token runs first via create_change meta dependencies
    - role: create_change

```


## Author Information
Phil White

#### License

GPL-3.0-or-later

#### Minimum Ansible Version

2.22.0

#### Platforms

- **GenericLinux**: ['all']


#### Dependencies

- **get_oauth_token**
  
  

<!-- DOCSIBLE END -->
