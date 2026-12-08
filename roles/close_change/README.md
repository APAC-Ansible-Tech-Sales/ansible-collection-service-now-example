<!-- DOCSIBLE START -->

# 📃 Role overview

## close_change

```
Role belongs to adoption_architects/service_now
Namespace - adoption_architects
Collection - service_now
Version - 1.0.3
Repository - https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example
```

Description: Close a ServiceNow change request with a caller-supplied close_code.






<details>
<summary><b>🧩 Argument Specifications in meta/argument_specs</b></summary>

#### Key: main

**Description**: 
- Resolves a change by number and chg_model, then closes it.
- Requires close_code of successful, successful_issues, or unsuccessful.
- Sets work_end to the current time in close_change_local_tz and writes close notes that include AAP job links.
- Fails when the change is already Closed or Canceled.
- Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.
- Requires the CONTROLLER_HOST environment variable and awx_job_id.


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




### Defaults

**These are static variables with lower priority**

#### File: defaults/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L3)   | bool | `True` |    
| [close_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L6)   | str | `%Y-%m-%d %H:%M:%S` |    
| [close_change_local_tz](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L9)   | str | `Pacific/Auckland` |    
| [close_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L12)   | list | `[]` |    
| [close_change_allowed_chg_models.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L13)   | str | `standard` |    
| [close_change_allowed_chg_models.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L14)   | str | `normal` |    
| [close_change_allowed_chg_models.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L15)   | str | `emergency` |    
| [close_change_allowed_close_codes](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L18)   | list | `[]` |    
| [close_change_allowed_close_codes.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L19)   | str | `successful` |    
| [close_change_allowed_close_codes.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L20)   | str | `successful_issues` |    
| [close_change_allowed_close_codes.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L21)   | str | `unsuccessful` |    
| [close_change_notes_by_code](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L24)   | dict | `{}` |    
| [close_change_notes_by_code.**successful**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L25)   | str | `Change completed successfully via AAP Job.` |    
| [close_change_notes_by_code.**successful_issues**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L26)   | str | `Change completed with issues via AAP Job.` |    
| [close_change_notes_by_code.**unsuccessful**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L27)   | str | `Change completed unsuccessfully via AAP Job.` |    
| [close_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L30)   | list | `[]` |    
| [close_change_fail_states.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L31)   | str | `closed` |    
| [close_change_fail_states.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/close_change/defaults/main.yml#L32)   | str | `canceled` |    





### Tasks


#### File: tasks/close.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Close change record in ServiceNow | servicenow.itsm.change_request | False |
| Capture closed change state | ansible.builtin.set_fact | False |

#### File: tasks/controller_links.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Build controller deep-links | ansible.builtin.set_fact | False |

#### File: tasks/main.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Run preflight checks | ansible.builtin.import_tasks | False |
| Resolve change record | ansible.builtin.import_tasks | False |
| Build controller deep-links | ansible.builtin.import_tasks | False |
| Plan close notes and work_end | ansible.builtin.import_tasks | False |
| Close the change record | ansible.builtin.import_tasks | False |
| Report close result | ansible.builtin.import_tasks | False |

#### File: tasks/plan_close.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Resolve work_end in the configured local timezone | ansible.builtin.set_fact | False |
| Compose final close notes | ansible.builtin.set_fact | False |

#### File: tasks/preflight.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Assert required inputs are defined and non-empty | ansible.builtin.assert | False |
| Require chg_model to be an allowed value | ansible.builtin.assert | False |
| Require close_code to be an allowed value | ansible.builtin.assert | False |

#### File: tasks/report.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Normalize report fields | ansible.builtin.set_fact | False |
| Publish close report stats for workflow inheritance | ansible.builtin.set_stats | False |
| Show close report | ansible.builtin.debug | False |

#### File: tasks/resolve.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Look up change requests by number | servicenow.itsm.change_request_info | False |
| Select the change matching chg_model | ansible.builtin.set_fact | False |
| Require exactly one usable change for the given number and model | ansible.builtin.assert | False |
| Capture change identifiers | ansible.builtin.set_fact | False |




## Playbook

```yml
---
# Example exercise of close_change against a ServiceNow PDI.
#
# Secrets are embedded for local testing only — do not commit or share this file.
# Requires CONTROLLER_HOST in the environment for job deep-links, e.g.:
#   CONTROLLER_HOST=https://controller.example.local ansible-playbook -i inventory test.yml
#
- name: Exercise close_change role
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
    # awx_workflow_job_id: "100"
    awx_user_first_name: Change
    awx_user_last_name: Manager

    # --- Change to close (normally inherited from create_change / set_stats) ---
    change_record: CHG0030014
    chg_model: normal

    # --- Closure outcome ---
    close_code: successful
    # close_code: successful_issues
    # close_code: unsuccessful

  roles:
    # get_oauth_token runs first via close_change meta dependencies
    - role: close_change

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
