from sqlalchemy.orm import Session
from collections import defaultdict
import models
import schemas


def create_task(db: Session, payload: schemas.TaskCreate) -> models.Task:
    task = models.Task(
        title=payload.title.strip(),
        description=payload.description,
        priority=payload.priority or "medium",
        due_date=payload.due_date,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks(db: Session, status: str = None, priority: str = None) -> list[models.Task]:
    query = db.query(models.Task)
    if status:
        query = query.filter(models.Task.status == status)
    if priority:
        query = query.filter(models.Task.priority == priority)
    return query.order_by(models.Task.created_at.desc()).all()


def get_task_by_id(db: Session, task_id: int) -> models.Task:
    return db.query(models.Task).filter(models.Task.id == task_id).first()


def update_task(db: Session, task_id: int, payload: schemas.TaskUpdate) -> models.Task:
    task = get_task_by_id(db, task_id)
    if not task:
        return None
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def update_task_status(db: Session, task_id: int, status: str) -> models.Task:
    task = get_task_by_id(db, task_id)
    if not task:
        return None
    task.status = status
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = get_task_by_id(db, task_id)
    if not task:
        return False
    db.delete(task)
    db.commit()
    return True


def get_summary(db: Session) -> dict:
    tasks = db.query(models.Task).all()
    status_counts = defaultdict(int)
    priority_counts = defaultdict(int)
    for t in tasks:
        status_counts[t.status] += 1
        priority_counts[t.priority] += 1
    return {
        "total": len(tasks),
        "by_status": dict(status_counts),
        "by_priority": dict(priority_counts),
    }
