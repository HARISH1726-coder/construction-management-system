from app import db
from datetime import datetime

class Project(db.Model):
    __tablename__ = 'projects'
    
    id = db.Column(db.Integer, primary_key=True)
    project_name = db.Column(db.String(150), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    contractor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) # Initially might not have a contractor
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)
    status = db.Column(db.String(50), nullable=False, default='Planning') # Planning, In Progress, Completed, On Hold
    
    # Relationships
    tasks = db.relationship('Task', backref='project', lazy=True, cascade='all, delete-orphan')
    materials = db.relationship('Material', backref='project', lazy=True, cascade='all, delete-orphan')
    progress_updates = db.relationship('ProgressUpdate', backref='project', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f"Project('{self.project_name}', '{self.status}')"
