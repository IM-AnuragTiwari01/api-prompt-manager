from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.prompt.dto import PromptRequestSchema, PromptResponseSchema, PromptUpdateSchema
from src.prompt import controller


prompt_route = APIRouter(prefix="/prompt")


@prompt_route.post("/upload-prompt", response_model=PromptResponseSchema)
def upload_prompt(body: PromptRequestSchema, db: Session = Depends(get_db)):
    return controller.upload_prompt(body, db)


@prompt_route.get("/all-prompts", response_model=List[PromptResponseSchema])
def all_prompts(project_id: Optional[UUID] = None, db: Session = Depends(get_db)):
    return controller.all_prompts(db, project_id)


@prompt_route.get("/get-prompt/{prompt_id}", response_model=PromptResponseSchema)
def get_prompt(prompt_id: UUID, db: Session = Depends(get_db)):
    return controller.get_prompt(prompt_id, db)


@prompt_route.get("/get-latest-prompt", response_model=PromptResponseSchema)
def get_latest_prompt(db: Session = Depends(get_db)):
    return controller.get_latest_prompt(db)


@prompt_route.get("/get-latest-prompt/{project_id}", response_model=PromptResponseSchema)
def get_latest_project_prompt(project_id: UUID, db: Session = Depends(get_db)):
    return controller.get_latest_prompt(db, project_id)


@prompt_route.put("/update-prompt/{prompt_id}", response_model=PromptResponseSchema)
def update_prompt(prompt_id: UUID, body: PromptUpdateSchema, db: Session = Depends(get_db)):
    return controller.update_prompt(prompt_id, body, db)


@prompt_route.delete("/delete-prompt/{prompt_id}", response_model=PromptResponseSchema)
def delete_prompt(prompt_id: UUID, db: Session = Depends(get_db)):
    return controller.delete_prompt(prompt_id, db)


@prompt_route.post("/restore-prompt/{prompt_id}", response_model=PromptResponseSchema)
def restore_prompt(prompt_id: UUID, db: Session = Depends(get_db)):
    return controller.restore_prompt(prompt_id, db)
