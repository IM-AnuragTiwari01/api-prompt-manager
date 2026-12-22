from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from src.projects.dto import ProjectCreateSchema, ProjectUpdateSchema
from src.projects.model import Project
from src.prompt.model import Prompts_DocSummary


def create_project(body: ProjectCreateSchema, db: Session):
    project = Project(**body.model_dump())
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def all_projects(db: Session):
    return db.query(Project).all()


def get_project(project_id: UUID, db: Session):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


def update_project(project_id: UUID, body: ProjectUpdateSchema, db: Session):
    project = get_project(project_id, db)
    updates = body.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="At least one project field must be provided")
    if any(value is None for value in updates.values()):
        raise HTTPException(status_code=422, detail="Project fields cannot be null")

    for field, value in updates.items():
        setattr(project, field, value)

    db.commit()
    db.refresh(project)
    return project


def delete_project(project_id: UUID, db: Session):
    project = get_project(project_id, db)
    project.is_active = False
    db.query(Prompts_DocSummary).filter(
        Prompts_DocSummary.project_id == project.id,
    ).update(
        {Prompts_DocSummary.is_active: False},
        synchronize_session="fetch",
    )
    db.commit()
    db.refresh(project)
    return project


def restore_project(project_id: UUID, db: Session):
    project = get_project(project_id, db)
    project.is_active = True
    db.query(Prompts_DocSummary).filter(
        Prompts_DocSummary.project_id == project.id,
    ).update(
        {Prompts_DocSummary.is_active: True},
        synchronize_session="fetch",
    )
    db.commit()
    db.refresh(project)
    return project
