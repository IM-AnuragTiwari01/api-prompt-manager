from typing import Optional
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from src.prompt.dto import PromptRequestSchema, PromptUpdateSchema
from src.prompt.model import Prompts_DocSummary
from src.projects.model import Project


def upload_prompt(body: PromptRequestSchema, db: Session):
    project = db.query(Project).filter(
        Project.id == body.project_id,
        Project.is_active.is_(True),
    ).first()
    if not project:
        raise HTTPException(status_code=404, detail="Active project not found")

    new_prompt = Prompts_DocSummary(**body.model_dump())

    db.add(new_prompt)
    db.commit()
    db.refresh(new_prompt)

    return new_prompt

def all_prompts(db: Session, project_id: Optional[UUID] = None):
    query = db.query(Prompts_DocSummary)
    if project_id is not None:
        query = query.filter(Prompts_DocSummary.project_id == project_id)
    return query.all()


def get_prompt(prompt_id: UUID, db: Session):
    prompt = db.query(Prompts_DocSummary).filter(Prompts_DocSummary.id == prompt_id).first()

    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")

    return prompt

def get_latest_prompt(db: Session, project_id: Optional[UUID] = None):
    query = db.query(Prompts_DocSummary)
    if project_id is not None:
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.is_active.is_(True),
        ).first()
        if not project:
            raise HTTPException(status_code=404, detail="Active project not found")
        query = query.filter(
            Prompts_DocSummary.project_id == project_id,
            Prompts_DocSummary.is_active.is_(True),
        )

    prompt = query.order_by(Prompts_DocSummary.created_at.desc()).first()

    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")

    return prompt


def update_prompt(prompt_id: UUID, body: PromptUpdateSchema, db: Session):
    prompt = get_prompt(prompt_id, db)
    updates = body.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="At least one prompt field must be provided")
    if any(value is None for value in updates.values()):
        raise HTTPException(status_code=422, detail="Prompt fields cannot be null")

    if "project_id" in updates:
        project = db.query(Project).filter(
            Project.id == updates["project_id"],
            Project.is_active.is_(True),
        ).first()
        if not project:
            raise HTTPException(status_code=404, detail="Active project not found")

    for field, value in updates.items():
        setattr(prompt, field, value)

    db.commit()
    db.refresh(prompt)
    return prompt


def delete_prompt(prompt_id: UUID, db: Session):
    prompt = get_prompt(prompt_id, db)
    prompt.is_active = False
    db.commit()
    db.refresh(prompt)
    return prompt


def restore_prompt(prompt_id: UUID, db: Session):
    prompt = get_prompt(prompt_id, db)
    project = db.query(Project).filter(
        Project.id == prompt.project_id,
        Project.is_active.is_(True),
    ).first()
    if not project:
        raise HTTPException(status_code=400, detail="Cannot restore a prompt in an inactive project")

    prompt.is_active = True
    db.commit()
    db.refresh(prompt)
    return prompt