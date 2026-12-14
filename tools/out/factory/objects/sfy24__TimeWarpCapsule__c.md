# Time Warp Capsule (sfy24__TimeWarpCapsule__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Used by the 24TimeWarp application to track important milestones/events. It stores records of key manufacturing events (e.g., Special events during manufacturing operations like scrap, exceptions,...) with their corresponding timestamps.
- Name field: Name (Text)

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Category__c | Category | Picklist | global value set `TimeWarpCapsuleCategory`; restricted; values: `Announcement`, `Approval`, `Assignment`, `Bill Of Material`, `Calibration`, `Call`, `Capacity`, `Change Request`, `Coaching`, `Decision`, `Edit Form`, `Endorsement`, `Equipment Downtime`, `Exception`, `Exception (other)`, `Goal`, `History`, `Incident`, `Kanban`, `Knowledge`, `Maintenance`, `Material Variance`, `Messaging`, `Observation`, `Photo`, `Problem`, `Procedure`, `Process Parameter Change`, `Product`, `Product Consumed`, `Production Start/Stop`, `Product Transfer`, `Product Warranty`, `Qualifications`, `Quality Control`, `Question`, `Reward`, `Rework`, `Scan`, `Scrap`, `Search`, `Service Request`, `Shift`, `Supervising`, `Task`, `Time Entry`, `Tool Change/Setup`, `Waiting`; help: Activities within the manufacturing process for which events can occur. |
| sfy24__Date__c | Date | DateTime | help: Timestamp of the manufacturing event recorded in the Time Warp Capsule. |
| sfy24__Description__c | Description | LongTextArea | length 5000; help: Detailed description of the event. This text will appear as a tooltip in 24TimeWarp when you hover over the event record. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Icon__c | Icon | Picklist | global value set `TimeWarpCapsuleIcon`; restricted; values: `/img/icon/t4v35/standard/announcement.svg` (Announcement), `/img/icon/t4v35/standard/approval.svg` (Approval), `/img/icon/t4v35/standard/asset_action.svg` (Asset Action), `/img/icon/t4v35/standard/assignment.svg` (Assignment), `/img/icon/t4v35/standard/bill_of_materials.svg` (Bill Of Material), `/img/icon/t4v35/standard/business_hours.svg` (Business Hours), `/img/icon/t4v35/standard/calibration.svg` (Calibration), `/img/icon/t4v35/standard/call.svg` (Call), `/img/icon/t4v35/standard/capacity_plan.svg` (Capacity), `/img/icon/t4v35/standard/change_request.svg` (Change Request), `/img/icon/t4v35/standard/coaching.svg` (Coaching), `/img/icon/t4v35/standard/contact.svg` (Contact), `/img/icon/t4v35/standard/decision.svg` (Decision), `/img/icon/t4v35/standard/document.svg` (Document), `/img/icon/t4v35/standard/edit_form.svg` (Edit Form), `/img/icon/t4v35/standard/endorsement.svg` (Endorsement), `/img/icon/t4v35/standard/employee_job_position.svg` (Job), `/img/icon/t4v35/standard/event.svg` (Event), `/img/icon/t4v35/standard/forecasts.svg` (Forecast), `/img/icon/t4v35/standard/goals.svg` (Goal), `/img/icon/t4v35/utility/clock.svg` (History), `/img/icon/t4v35/standard/incident.svg` (Incident), `/img/icon/t4v35/standard/kanban.svg` (Kanban), `/img/icon/t4v35/standard/knowledge.svg`, `/img/icon/t4v35/standard/learner_program.svg` (Learner Program), `/img/icon/t4v35/standard/lightning_component.svg` (Lightning), `/img/icon/t4v35/standard/logging.svg` (Logging), `/img/icon/t4v35/standard/maintenance_plan.svg` (Maintenance), `/img/icon/t4v35/standard/messaging_conversation.svg` (Messaging), `/img/icon/t4v35/standard/note.svg` (Note), `/img/icon/t4v35/standard/observation_component.svg` (Observation), `/img/icon/t4v35/standard/operation_plan.svg` (Operations Plan), `/img/icon/t4v35/standard/operating_hours.svg` (Operatin Hours), `/img/icon/t4v35/standard/omni_supervisor.svg` (Supervising), `/img/icon/t4v35/standard/photo.svg` (Photo), `/img/icon/t4v35/standard/procedure.svg` (Procedure), `/img/icon/t4v35/standard/problem.svg` (Problem), `/img/icon/t4v35/standard/process_exception.svg` (Exception), `/img/icon/t4v35/standard/product.svg` (Product), `/img/icon/t4v35/standard/product_consumed.svg` (Product Consumed), `/img/icon/t4v35/standard/product_transfer.svg` (Product Transfer), `/img/icon/t4v35/standard/product_warranty_term.svg` (Product Warranty), `/img/icon/t4v35/standard/qualifications.svg` (Qualifications), `/img/icon/t4v35/standard/question_feed.svg` (Question), `/img/icon/t4v35/standard/reward.svg` (Reward), `/img/icon/t4v35/standard/scan_card.svg` (Scan), `/img/icon/t4v35/standard/search.svg` (Search), `/img/icon/t4v35/standard/shift.svg` (Shift), `/img/icon/t4v35/standard/task.svg` (Task), `/img/icon/t4v35/standard/timesheet_entry.svg` (Time Entry), `/img/icon/t4v35/standard/waits.svg` (Waiting), `/img/icon/t4v35/standard/service_request.svg` (Service Request); help: The Icon representing the event or it's category. Used in conjunction with Icon Background Color. Either use a hardlink to the icon or use the salesforce icons… |
| sfy24__IconBackground__c | Icon Background | Picklist | global value set `TimeWarpCapsuleIconBackground`; restricted; values: `#107cad` (Blue), `#2e844a` (Green), `#444444` (Black), `#9050e9` (Purple), `#5867e8` (Indigo), `#0b827c` (Teal), `#e3066a` (Pink), `#ea001e` (Red); help: The background color of the icon. |
| sfy24__MainRecordId__c | Main Record Id | Text | length 68; help: The ID of the top-level record in a hierarchical set of the given Record Id. This allows the 24TimeWarp application to display all associated events at the hig… |
| sfy24__ParentRecordId__c | Parent Record Id | Text | length 68; help: The ID of the immediate parent record in a hierarchical set related to the given Record Id. This field indicates the direct relationship of this record to anot… |
| sfy24__RecordId__c | Record Id | Text | length 68; required; help: The unique identifier of the tracked object for this Time Warp Capsule record. This field stores the specific ID (e.g. Operation )of the event being recorded. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
