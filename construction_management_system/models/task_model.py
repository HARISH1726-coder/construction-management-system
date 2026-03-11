from app import db
from datetime import datetime

class Task(db.Model):
    __tablename__ = 'tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    task_name = db.Column(db.String(150), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='Pending') # Pending, In Progress, Completed
    update_date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"Task('{self.task_name}', '{self.status}')"
