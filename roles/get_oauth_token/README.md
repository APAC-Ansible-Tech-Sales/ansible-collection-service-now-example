<!-- DOCSIBLE START -->

# 📃 Role overview

## get_oauth_token

```
Role belongs to adoption_architects/service_now
Namespace - adoption_architects
Collection - service_now
Version - 1.0.4
Repository - https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example
```

Description: Service Now Automation






<details>
<summary><b>🧩 Argument Specifications in meta/argument_specs</b></summary>

#### Key: main

**Description**: Get an access token for the ServiceNow instance.

**Options**:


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




### Defaults

**These are static variables with lower priority**

#### File: defaults/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [hide_logs](https://github.com/APAC-Ansible-Tech-Sales/ansible-collection-service-now-example/blob/main/roles/get_oauth_token/defaults/main.yml#L2)   | bool | `True` |    





### Tasks


#### File: tasks/main.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Assert | block | False |
| Assert variables are defined | ansible.builtin.assert | False |
| Get token | block | False |
| Get oauth token | ansible.builtin.uri | False |
| Set token as fact | ansible.builtin.set_fact | False |




## Playbook

```yml
---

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

No dependencies specified.
<!-- DOCSIBLE END -->
