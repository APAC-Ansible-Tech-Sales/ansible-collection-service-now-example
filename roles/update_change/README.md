<!-- DOCSIBLE START -->

# 📃 Role overview

## update_change

```
Role belongs to adoption_architects/service_now
Namespace - adoption_architects
Collection - service_now
Version - 1.0.3
Repository - https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example
```

Description: Update a ServiceNow change request work_start or work notes.






<details>
<summary><b>🧩 Argument Specifications in meta/argument_specs</b></summary>

#### Key: main

**Description**: 
- Resolves a change by number and chg_model, then either moves it to implement with work_start, moves it to review with an automated note, or writes custom work notes only.
- When work_notes is set, the role updates notes and skips implement/review.
- When update_type is implement, work_start_time defaults to the current time in update_change_local_tz, the change state is set to implement, u_devops_tool_url is set to the AAP workflow URL (or job URL), and a work note records the actor plus AAP job and workflow URLs.
- If the change is already in implement, implement updates are skipped.
- When update_type is review, the change is moved to review and update_change_review_note is written as a work note. work_start is not set.
- When update_type is notes, only work_notes is written.
- work_start on the record is not overwritten if it is already populated.
- Fails when the change is Closed or Canceled.
- Depends on get_oauth_token, which runs first and sets servicenow_access_token from client credentials.
- Requires CONTROLLER_HOST, awx_job_id, awx_user_first_name, and awx_user_last_name when update_type is implement.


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




### Defaults

**These are static variables with lower priority**

#### File: defaults/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L3)   | bool | `True` |    
| [update_change_datetime_fmt](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L6)   | str | `%Y-%m-%d %H:%M:%S` |    
| [update_change_local_tz](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L9)   | str | `Pacific/Auckland` |    
| [update_change_allowed_chg_models](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L12)   | list | `[]` |    
| [update_change_allowed_chg_models.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L13)   | str | `standard` |    
| [update_change_allowed_chg_models.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L14)   | str | `normal` |    
| [update_change_allowed_chg_models.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L15)   | str | `emergency` |    
| [update_change_allowed_update_types](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L17)   | list | `[]` |    
| [update_change_allowed_update_types.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L18)   | str | `implement` |    
| [update_change_allowed_update_types.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L19)   | str | `review` |    
| [update_change_allowed_update_types.**2**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L20)   | str | `notes` |    
| [update_change_review_note](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L23)   | str | `Ready for review` |    
| [work_start_time](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L27)   | str |  |    
| [work_notes](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L30)   | str |  |    
| [update_change_fail_states](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L33)   | list | `[]` |    
| [update_change_fail_states.**0**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L34)   | str | `closed` |    
| [update_change_fail_states.**1**](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/update_change/defaults/main.yml#L35)   | str | `canceled` |    





### Tasks


#### File: tasks/controller_links.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Build controller deep-links | ansible.builtin.set_fact | False |

#### File: tasks/main.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Run preflight checks | ansible.builtin.import_tasks | False |
| Resolve change record | ansible.builtin.import_tasks | False |
| Build controller deep-links | ansible.builtin.import_tasks | True |
| Add work notes to the change record | ansible.builtin.import_tasks | True |
| Set work_start and move the change to implement | ansible.builtin.import_tasks | True |
| Move the change to review | ansible.builtin.import_tasks | True |
| Report update result | ansible.builtin.import_tasks | False |

#### File: tasks/preflight.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Assert required inputs are defined and non-empty | ansible.builtin.assert | False |
| Require chg_model to be an allowed value | ansible.builtin.assert | False |
| Require update_type to be an allowed value | ansible.builtin.assert | False |
| Require work_notes when update_type is notes | ansible.builtin.assert | True |

#### File: tasks/report.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Normalize report fields | ansible.builtin.set_fact | False |
| Publish update report stats for workflow inheritance | ansible.builtin.set_stats | False |
| Show update report | ansible.builtin.debug | False |

#### File: tasks/resolve.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Look up change requests by number | servicenow.itsm.change_request_info | False |
| Select the change matching chg_model | ansible.builtin.set_fact | False |
| Require exactly one usable change for the given number and model | ansible.builtin.assert | False |
| Capture change identifiers | ansible.builtin.set_fact | False |
| Skip implement updates when the change is already in implement | block | True |
| Note that implement updates will be skipped | ansible.builtin.debug | False |
| Capture skipped implement result | ansible.builtin.set_fact | False |
| Allow implement updates when the change is not already in implement | ansible.builtin.set_fact | True |

#### File: tasks/update_review.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Move change to review with automated note | servicenow.itsm.change_request | False |
| Capture review update result | ansible.builtin.set_fact | False |

#### File: tasks/update_work_notes.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Update work_notes in ServiceNow | servicenow.itsm.change_request | False |
| Capture work_notes result | ansible.builtin.set_fact | False |

#### File: tasks/update_work_start.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Require controller context for implement updates | ansible.builtin.assert | False |
| Resolve work_start_time to local now when unset | ansible.builtin.set_fact | False |
| Validate work_start_time format | ansible.builtin.assert | False |
| Skip overwriting work_start when it is already set | block | True |
| Note that work_start will not be overwritten | ansible.builtin.debug | False |
| Capture existing work_start value | ansible.builtin.set_fact | False |
| Choose work_start value to send | ansible.builtin.set_fact | False |
| Choose AAP URL to store on the change | ansible.builtin.set_fact | False |
| Compose implement work notes | ansible.builtin.set_fact | False |
| Update work_start, workflow URL, notes, and set state to implement | servicenow.itsm.change_request | False |
| Capture work_start update result | ansible.builtin.set_fact | False |




## Playbook

```yml
---
# Example exercise of update_change against a ServiceNow.
#
# Secrets are embedded for local testing only — do not commit or share this file.
# Requires CONTROLLER_HOST in the environment for job deep-links, e.g.:
#   CONTROLLER_HOST=https://controller.example.local ansible-playbook -i inventory test.yml
#
- name: Exercise update_change role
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

    # --- Change to update (normally inherited from create_change / set_stats) ---
    change_record: CHG0030014
    chg_model: normal

    # --- implement: set work_start and move to implement ---
    update_type: notes
    # work_start_time: "2026-12-08 01:00:00"
    # update_change_local_tz: Pacific/Auckland

    # --- Or review: move to review with automated note ---
    # update_type: review
    # update_change_review_note: "Ready for review"

    # --- Or notes only (skips implement/review) ---
    work_notes: "Patch job started from AAP. The automation ran successfully."

  roles:
    # get_oauth_token runs first via update_change meta dependencies
    - role: update_change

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
