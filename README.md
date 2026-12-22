# API Prompt Manager

FastAPI service for managing prompts grouped by projects.

## Features

- Create, list, retrieve, update, and soft-delete projects.
- Restore an inactive project and its prompts.
- Create, list, retrieve, update, soft-delete, and restore prompts.
- Associate each prompt with one project through a foreign key.
- Validate that prompts can only be created or moved into active projects.

Deleting a project sets its `is_active` flag to `false` and deactivates its prompts. Restoring the project sets the project's and all of its prompts' `is_active` flags to `true`. Prompt and project listing endpoints include inactive records; check `is_active` to identify them.

## Database upgrade

The application creates missing tables at startup, but SQLAlchemy's `create_all` does not alter or rename existing tables.

- If the database has the current prompt schema (`project_id` and `is_active`) in `prompts_docsummary`, run [`migrations/002_rename_prompts_table.sql`](./migrations/002_rename_prompts_table.sql) before deploying the renamed model. This renames the table to `prompts` without deleting its records.
- If the database still has the old schema without `project_id` and `is_active`, [`migrations/001_reset_prompt_table.sql`](./migrations/001_reset_prompt_table.sql) drops that table and its prompt records. Run it only if you accept losing those records; then deploy, and startup will create the new `prompts` table.
- If there is no prompt table yet, deploy directly; startup creates `prompts`.

Back up production data before running database migrations. Do not drop the `projects` table.

## API endpoints

All endpoints are available under the `/project` and `/prompt` prefixes.

### Projects

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/project/add-project` | Create a project (`name`, `description`) |
| `GET` | `/project/all-projects` | List all projects, including inactive projects |
| `GET` | `/project/get-project/{project_id}` | Retrieve a project |
| `PUT` | `/project/update-project/{project_id}` | Update the supplied `name` and/or `description` |
| `DELETE` | `/project/delete-project/{project_id}` | Soft-delete a project and deactivate its prompts |
| `POST` | `/project/restore-project/{project_id}` | Restore a project and reactivate its prompts |

Creating a project returns its UUID in the response `id` field. The frontend can display this ID after creation and copy it to the clipboard; no additional backend endpoint is needed.

### Prompts

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/prompt/upload-prompt` | Create a prompt (`prompt`, `project_id`) |
| `GET` | `/prompt/all-prompts` | List prompts; optionally filter with `?project_id={project_id}` |
| `GET` | `/prompt/get-prompt/{prompt_id}` | Retrieve a prompt |
| `GET` | `/prompt/get-latest-prompt` | Retrieve the most recently created prompt |
| `GET` | `/prompt/get-latest-prompt/{project_id}` | Retrieve the most recently created active prompt for a project |
| `PUT` | `/prompt/update-prompt/{prompt_id}` | Update the supplied `prompt` and/or `project_id` |
| `DELETE` | `/prompt/delete-prompt/{prompt_id}` | Soft-delete a prompt |
| `POST` | `/prompt/restore-prompt/{prompt_id}` | Restore a prompt if its project is active |

Use the interactive API documentation at `/docs` to inspect request and response schemas.
