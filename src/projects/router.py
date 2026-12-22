from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.projects import controller
from src.projects.dto import ProjectCreateSchema, ProjectResponseSchema, ProjectUpdateSchema
from src.utils.db import get_db


project_route = APIRouter(prefix="/project")


@project_route.post("/add-project", response_model=ProjectResponseSchema)
def create_project(body: ProjectCreateSchema, db: Session = Depends(get_db)):
    return controller.create_project(body, db)


@project_route.get("/all-projects", response_model=List[ProjectResponseSchema])
def all_projects(db: Session = Depends(get_db)):
    return controller.all_projects(db)


@project_route.get("/get-project/{project_id}", response_model=ProjectResponseSchema)
def get_project(project_id: UUID, db: Session = Depends(get_db)):
    return controller.get_project(project_id, db)


@project_route.put("/update-project/{project_id}", response_model=ProjectResponseSchema)
def update_project(project_id: UUID, body: ProjectUpdateSchema, db: Session = Depends(get_db)):
    return controller.update_project(project_id, body, db)


@project_route.delete("/delete-project/{project_id}", response_model=ProjectResponseSchema)
def delete_project(project_id: UUID, db: Session = Depends(get_db)):
    return controller.delete_project(project_id, db)


@project_route.post("/restore-project/{project_id}", response_model=ProjectResponseSchema)
def restore_project(project_id: UUID, db: Session = Depends(get_db)):
    return controller.restore_project(project_id, db)
