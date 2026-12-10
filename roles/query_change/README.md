<!-- DOCSIBLE START -->

# 📃 Role overview

## query_change

```
Role belongs to adoption_architects/service_now
Namespace - adoption_architects
Collection - service_now
Version - 1.0.4
Repository - https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example
```

Description: Query a ServiceNow change until it reaches a desired state and is within its change window.






<details>
<summary><b>🧩 Argument Specifications in meta/argument_specs</b></summary>

#### Key: main

**Description**: 
- Looks up changes by number, selects the record whose type matches chg_model (so inactive/closed duplicates are still found), then queries by sys_id until it reaches desired_state (scheduled, implement, or review), or until retries are exhausted.
- Fails immediately once the change is Closed or Canceled.
- After the desired state is reached, confirms the current UTC time falls within the change record start_date and end_date window.
- Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.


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




### Defaults

**These are static variables with lower priority**

#### File: defaults/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L3)   | bool | `True` |    
| [query_change_retries](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L6)   | int | `6` |    
| [query_change_delay](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L7)   | int | `8` |    
| [query_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L10)   | str | `%Y-%m-%d %H:%M:%S` |    
| [query_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L13)   | list | `[]` |    
| [query_change_allowed_chg_models.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L14)   | str | `standard` |    
| [query_change_allowed_chg_models.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L15)   | str | `normal` |    
| [query_change_allowed_chg_models.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L16)   | str | `emergency` |    
| [query_change_allowed_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L19)   | list | `[]` |    
| [query_change_allowed_states.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L20)   | str | `scheduled` |    
| [query_change_allowed_states.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L21)   | str | `implement` |    
| [query_change_allowed_states.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L22)   | str | `review` |    
| [query_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L25)   | list | `[]` |    
| [query_change_fail_states.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L26)   | str | `closed` |    
| [query_change_fail_states.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/query_change/defaults/main.yml#L27)   | str | `canceled` |    





### Tasks


#### File: tasks/main.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Run preflight checks | ansible.builtin.import_tasks | False |
| Query change record until desired or terminal state | ansible.builtin.import_tasks | False |
| Validate current time is within the change window | ansible.builtin.import_tasks | False |
| Report query result | ansible.builtin.import_tasks | False |

#### File: tasks/preflight.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Assert required inputs are defined and non-empty | ansible.builtin.assert | False |
| Require chg_model to be an allowed value | ansible.builtin.assert | False |
| Require desired_state to be an allowed value | ansible.builtin.assert | False |

#### File: tasks/query.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Look up change requests by number | servicenow.itsm.change_request_info | False |
| Select the change matching chg_model | ansible.builtin.set_fact | False |
| Require exactly one usable change for the given number and model | ansible.builtin.assert | False |
| Capture change identifiers | ansible.builtin.set_fact | False |
| Query ServiceNow for change record state by sys_id | servicenow.itsm.change_request_info | False |
| Capture queried change fields | ansible.builtin.set_fact | False |
| Fail when the change became closed or canceled while querying | ansible.builtin.fail | True |
| Fail when the change did not reach the desired state | ansible.builtin.fail | True |

#### File: tasks/report.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Normalize report fields | ansible.builtin.set_fact | False |
| Publish query report stats for workflow inheritance | ansible.builtin.set_stats | False |
| Show query report | ansible.builtin.debug | False |

#### File: tasks/validate_window.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Require change window bounds on the record | ansible.builtin.assert | False |
| Capture current UTC time for the window check | ansible.builtin.set_fact | False |
| Validate current UTC time is within the change window | ansible.builtin.assert | False |




## Playbook

```yml
---
# Example exercise of query_change against a ServiceNow.
#
# Secrets are embedded for local testing only — do not commit or share this file.
#
- name: Exercise query_change role
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    # --- ServiceNow OAuth ---
    servicenow_instance: https://dev498994.service-now.com
    servicenow_client_id: ""
    servicenow_client_secret: ''

    # --- Change to query (normally inherited from create_change / set_stats) ---
    change_record: CHG0030014
    chg_model: normal
    desired_state: scheduled

    # --- Optional query overrides ---
    # query_change_retries: 3
    # query_change_delay: 10

  roles:
    # get_oauth_token runs first via query_change meta dependencies
    - role: query_change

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
