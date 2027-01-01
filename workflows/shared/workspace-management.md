# Separate private workspaces (explicit design)

Each workflow gets its own user-controlled private working directory, independent profiles, evidence, documents and trackers. Names are conceptual examples, not mandatory paths or actual folders in this public repository. Do not create a shared applicant root, global profile, or global tracker. No implicit cross-workflow data access or synchronization. Use host-supported files/tables; no database, Python, agent runtime or installed scheduler required.

Typical PhD application workspace:

```text
PhD_Applicant_Workspace/
  01_Master_Profile/          # own master CV, approved profile, supplied evidence
  02_Discovery/               # dated Excel/CSV, coverage and private snapshots
  03_Application_Management/  # own tracker, readiness and priority records
  04_Applications/<vacancy_id>/
    Research_Dossier/
    Application_Documents/
    Assessment_and_QA/
  05_Optional_Outreach/       # own permitted draft collection and correspondence history
  06_Interview_Preparation/   # planned skill, actual authorized feedback
  07_Academic_Development/    # gap analysis and development roadmap
```

Postdoc workspace: independent Postdoc_Applicant_Workspace with its own profile, discovery, application management, per-vacancy research dossiers/documents/QA, optional interview preparation and development. No PhD outreach skill for postdocs. Master's workspace: independent Masters_Applicant_Workspace, own profile/transcripts, discovery, admission/application records, separate scholarship routes/evidence, per-programme-intake documents/QA, optional interview preparation and development. Supervisor workspace: independent Supervisor_Outreach_Workspace, own profile/interests, researcher discovery, selected research/contact dossiers, one private relationship tracker, approved consolidated correspondence/assessment and history; no application readiness score or admission package. Postdoctoral host discovery stays discovery/tracking only.

Create only requested and supported artifacts/stages, omit irrelevant empty folders; store original evidence/master and dated independent target versions with stable IDs, approval/checkpoint records, and safe filenames. Keep original prior snapshot and preserve user edits. Where tracker format requested, use private Excel with matching CSV as appropriate or available structured record; discovery deliverables remain exactly per finder. Separate assessment report(s) / source verification and missing items. If no private persistence or file-format tools available, return verified material in available format, explain missing artifact and suggest user-controlled save/import; do not fabricate files. Explicit applicant-provided copies of relevant evidence across workspaces allowed only by request and with provenance; no automatic reuse or merging. Public repository contains instructions only.
