# Copilot task: integrate project-based prompts into this frontend

Update this frontend to work with the API Prompt Manager backend's project-based prompt features. First inspect the existing frontend structure, framework, API client, routing, components, styling, and tests. Follow its established patterns; do not replace the stack or redesign unrelated screens. Implement the changes, run the relevant checks, and summarize the files changed.

## Product behavior

- Users can create, view, edit, and soft-delete projects.
- Users can copy a project's UUID after creating it and later from the project list/details.
- Prompts belong to one project. Users can create, view, edit, and soft-delete prompts within a selected project.
- A prompt can be moved to another active project while editing.
- Inactive projects and prompts remain in API list responses. Show their status clearly and provide restore actions.
- Deleting a project deactivates the project and its prompts. Restoring a project reactivates the project and its prompts.
- The backend currently restores every prompt in the project when restoring the project, even prompts that were individually inactive beforehand. Reflect the API's actual response rather than implying it only restores previously active prompts.
- Users must not create or move prompts into an inactive project. Prefer hiding inactive projects from prompt selection, while still showing them in project management.
- Keep existing prompt functionality and visual conventions wherever practical.

## API

Use the frontend's existing API client and base URL configuration. The backend serves the routes below (no `/api` prefix is configured in the app):

### Projects

| Method | Path | Request body | Result |
| --- | --- | --- | --- |
| `POST` | `/project/add-project` | `{"name":"...","description":"..."}` | Project |
| `GET` | `/project/all-projects` | — | Project array, including inactive |
| `GET` | `/project/get-project/{project_id}` | — | Project |
| `PUT` | `/project/update-project/{project_id}` | `{"name":"..."}` and/or `{"description":"..."}` | Updated project |
| `DELETE` | `/project/delete-project/{project_id}` | — | Inactive project |
| `POST` | `/project/restore-project/{project_id}` | — | Active project; its prompts are also reactivated |

### Prompts

| Method | Path | Request body/query | Result |
| --- | --- | --- | --- |
| `POST` | `/prompt/upload-prompt` | `{"prompt":"...","project_id":"<UUID>"}` | Prompt |
| `GET` | `/prompt/all-prompts` | Optional `?project_id=<UUID>` | Prompt array, including inactive |
| `GET` | `/prompt/get-prompt/{prompt_id}` | — | Prompt |
| `GET` | `/prompt/get-latest-prompt` | — | Most recently created prompt |
| `GET` | `/prompt/get-latest-prompt/{project_id}` | — | Most recently created active prompt for the project |
| `PUT` | `/prompt/update-prompt/{prompt_id}` | `{"prompt":"..."}` and/or `{"project_id":"<UUID>"}` | Updated prompt |
| `DELETE` | `/prompt/delete-prompt/{prompt_id}` | — | Inactive prompt |
| `POST` | `/prompt/restore-prompt/{prompt_id}` | — | Active prompt, only if its project is active |

The backend returns these fields:

```json
{
  "id": "UUID",
  "name": "Project name",
  "description": "Project description",
  "is_active": true,
  "created_at": "ISO-8601 datetime"
}
```

```json
{
  "id": "UUID",
  "prompt": "Prompt text",
  "project_id": "UUID",
  "is_active": true,
  "created_at": "ISO-8601 datetime"
}
```

The project shape applies to project responses; the prompt shape applies to prompt responses. Project `name` and `description`, and prompt `prompt` and `project_id`, are required on create. Update payloads can contain only the fields being changed.

Project creation already returns the new project's UUID in the response `id` field. Do not add a backend endpoint for copying IDs.

## UI expectations

- Provide a way to browse/select projects and view prompts filtered to the selected project.
- Provide create and edit forms for both entity types. Prompt forms must submit the selected `project_id`.
- After project creation, make the returned `id` easy to see and copy. Add a copy-ID action for existing projects too, so users can retrieve the UUID later.
- Copy only the exact UUID (without labels or extra whitespace) using the browser clipboard API and show clear success/failure feedback. Keep the action keyboard accessible and use the frontend's existing toast/notification pattern if available.
- If clipboard access is unavailable or denied, show the ID in selectable text so the user can copy it manually; do not report success when copying failed.
- Display loading, empty, success, and error states. Surface API error details where available; do not silently swallow failed operations.
- Clearly distinguish active and inactive items. Offer restore for inactive projects/prompts and soft-delete for active items.
- Confirm destructive-looking delete actions and explain that deleting a project also deactivates its prompts.
- After successful create/update/delete/restore actions, refresh or update affected data so project status and prompt lists stay in sync.
- Keep the UI accessible and responsive, and add or update focused tests for the new flows using existing test conventions.
- Add a focused test verifying the project UUID returned from project creation is displayed and the copy action writes that exact value to the clipboard, including clipboard failure feedback.

## Constraints

- Do not change backend API contracts or add backend code as part of this task.
- Do not hardcode a deployment URL if the frontend already has environment-based configuration.
- Inspect the frontend's existing authentication behavior and preserve it; the current backend routes do not show an auth dependency, so do not invent a new auth flow.
- Run existing lint, type-check, build, and/or tests as available, and report any failures that are unrelated to this integration.
