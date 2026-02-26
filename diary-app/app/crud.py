from sqlalchemy.orm import Session
from datetime import date
from . import models


def get_or_create_diary(db: Session, diary_date: date):
    diary = db.query(models.Diary).filter(models.Diary.date == diary_date).first()

    if not diary:
        diary = models.Diary(date=diary_date)
        db.add(diary)
        db.commit()
        db.refresh(diary)

    return diary


def create_task(db: Session, diary_id: int, title: str):
    task = models.Task(title=title, diary_id=diary_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def update_task_status(db: Session, task_id: int, completed: bool):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task:
        task.completed = completed
        db.commit()
        db.refresh(task)
    return task