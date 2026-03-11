from app import db
from datetime import datetime

class ProgressUpdate(db.Model):
    __tablename__ = 'progress_updates'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(255), nullable=True) # Filename of the uploaded image
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"ProgressUpdate('{self.project_id}', '{self.date}')"
