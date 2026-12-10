# AAP configuration

Example Ansible Automation Platform objects for running this collection’s ServiceNow change roles.

## Workflow: ServiceNow_RHELPatching

End-to-end RHEL patching flow that syncs the project, opens a ServiceNow change, waits for approval, checks the change is scheduled, moves it through implement/review, runs a patch job, then closes the change (successful or unsuccessful).

```text
project_sync
  -> create_change
    -> change_approved
      -> query_change_status
           success -> update_change_notes
                        -> update_change_implement
                           -> rhel_patch
                                success -> update_change_review_success -> close_change_success
                                failure -> update_change_failed_review  -> close_change_failed
           failure -> update_change_query_failed
```

### Adding this template to AAP

1. Create the referenced project, inventory, label, and job templates in AAP first (`ServiceNow_CreateChange`, `ServiceNow_QueryChange`, `ServiceNow_UpdateChange`, `ServiceNow_CloseChange`, `RHELPatchDummy`).
2. Add the YAML below to your `controller_workflows` vars for [`infra.aap_configuration.controller_workflow_job_templates`](https://github.com/redhat-cop/infra.aap_configuration/tree/devel/roles/controller_workflow_job_templates).
3. Run that role against your controller so the workflow and nodes are created or updated.

Adjust organization, inventory, project name, and extra vars to match your environment.

### Example (`controller_workflows`)

```yaml
controller_workflows:
  - name: ServiceNow_RHELPatching
    description: ""
    organization: Default
    inventory: Demo Inventory
    labels:
      - ServiceNow
    survey_enabled: true
    allow_simultaneous: false
    ask_variables_on_launch: false
    ask_inventory_on_launch: false
    ask_scm_branch_on_launch: true
    ask_limit_on_launch: false
    ask_labels_on_launch: false
    ask_skip_tags_on_launch: false
    ask_tags_on_launch: false
    webhook_service: ""
    destroy_current_nodes: false
    extra_vars:
      awx_job_launch_type: manual
      change_window_minutes: "120"
      change_window_start: "00:00:00"
      change_window_end: "23:59:59"
      change_window_days: 1 2 3 4 5 6 7
      chg_model: normal
      assignment_group: Change Management
      business_service: IT Services
      cmdb_ci: "null"
      priority: moderate
      risk: low
      impact: low
      short_description: AAP create_change role example
      description: >-
        Example change opened by roles/create_change/tests/test.yml to validate OAuth
        and change creation.
      justification: Validate ServiceNow automation from Ansible, for testing.
      implementation_plan: Run the create_change role and verify the CHG number.
      risk_impact_analysis: Low risk; non-production instance.
      test_plan: Confirm the change record exists and fields are populated.
      backout_plan: Cancel or delete the example change request.
      u_outage_required: true
      u_technical_approval_required: false
      u_cab_required: false
      hide_logs: false
    simplified_workflow_nodes:
      - identifier: project_sync
        unified_job_template: ansible-collection-service-now-example (APAC-Ansible-Tech-Sales)
        all_parents_must_converge: false
        success_nodes:
          - create_change
        failure_nodes: []
        always_nodes: []

      - identifier: create_change
        unified_job_template: ServiceNow_CreateChange
        all_parents_must_converge: false
        success_nodes:
          - change_approved
        failure_nodes: []
        always_nodes: []

      - identifier: change_approved
        approval_node:
          name: Change Approved
          description: The change has been approved and moved to scheduled
          timeout: 0
        all_parents_must_converge: false
        success_nodes:
          - query_change_status
        failure_nodes: []
        always_nodes: []

      - identifier: query_change_status
        unified_job_template: ServiceNow_QueryChange
        extra_data:
          desired_state: scheduled
        all_parents_must_converge: false
        success_nodes:
          - update_change_notes
        failure_nodes:
          - update_change_query_failed
        always_nodes: []

      - identifier: update_change_query_failed
        unified_job_template: ServiceNow_UpdateChange
        extra_data:
          update_type: notes
          work_notes: Failed to query the change state correctly
        all_parents_must_converge: false
        success_nodes: []
        failure_nodes: []
        always_nodes: []

      - identifier: update_change_notes
        unified_job_template: ServiceNow_UpdateChange
        extra_data:
          update_type: notes
          work_notes: Patching will now start
        all_parents_must_converge: false
        success_nodes:
          - update_change_implement
        failure_nodes: []
        always_nodes: []

      - identifier: update_change_implement
        unified_job_template: ServiceNow_UpdateChange
        extra_data:
          update_type: implement
        all_parents_must_converge: false
        success_nodes:
          - rhel_patch
        failure_nodes: []
        always_nodes: []

      - identifier: rhel_patch
        unified_job_template: RHELPatchDummy
        all_parents_must_converge: false
        success_nodes:
          - update_change_review_success
        failure_nodes:
          - update_change_failed_review
        always_nodes: []

      - identifier: update_change_review_success
        unified_job_template: ServiceNow_UpdateChange
        extra_data:
          update_type: review
        all_parents_must_converge: false
        success_nodes:
          - close_change_success
        failure_nodes: []
        always_nodes: []

      - identifier: update_change_failed_review
        unified_job_template: ServiceNow_UpdateChange
        extra_data:
          update_type: review
        all_parents_must_converge: false
        success_nodes:
          - close_change_failed
        failure_nodes: []
        always_nodes: []

      - identifier: close_change_success
        unified_job_template: ServiceNow_CloseChange
        extra_data:
          close_code: successful
          close_change_close_notes: RHEL patching done
        all_parents_must_converge: false
        success_nodes: []
        failure_nodes: []
        always_nodes: []

      - identifier: close_change_failed
        unified_job_template: ServiceNow_CloseChange
        extra_data:
          close_code: unsuccessful
          close_change_close_notes: RHEL patching failed
        all_parents_must_converge: false
        success_nodes: []
        failure_nodes: []
        always_nodes: []
```
