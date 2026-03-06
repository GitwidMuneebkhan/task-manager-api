from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API", description="A REST API for managing tasks and to-do lists", version="1.0.0")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/tasks", response_model=schemas.TaskResponse, status_code=201)
def create_task(payload: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Create a new task."""
    return crud.create_task(db, payload)


@app.get("/tasks", response_model=list[schemas.TaskResponse])
def list_tasks(
    status: str = Query(None, description="Filter by status: pending, in_progress, done"),
    priority: str = Query(None, description="Filter by priority: low, medium, high"),
    db: Session = Depends(get_db)
):
    """List all tasks with optional filters."""
    return crud.get_tasks(db, status=status, priority=priority)


@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Get a single task by ID."""
    task = crud.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, payload: schemas.TaskUpdate, db: Session = Depends(get_db)):
    """Update an existing task."""
    task = crud.update_task(db, task_id, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.patch("/tasks/{task_id}/status", response_model=schemas.TaskResponse)
def update_status(task_id: int, payload: schemas.StatusUpdate, db: Session = Depends(get_db)):
    """Update only the status of a task."""
    task = crud.update_task_status(db, task_id, payload.status)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task by ID."""
    deleted = crud.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task {task_id} deleted successfully"}


@app.get("/tasks/summary/stats")
def task_summary(db: Session = Depends(get_db)):
    """Return a summary of tasks by status and priority."""
    return crud.get_summary(db)
