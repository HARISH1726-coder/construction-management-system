from app import db
from flask_login import UserMixin
from datetime import datetime

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) # 'admin', 'contractor', 'owner'
    
    # Relationships mapping to projects
    projects_owned = db.relationship('Project', foreign_keys='Project.owner_id', backref='owner', lazy=True, cascade='all, delete')
    projects_contracted = db.relationship('Project', foreign_keys='Project.contractor_id', backref='contractor', lazy=True)

    def __repr__(self):
        return f"User('{self.name}', '{self.email}', '{self.role}')"
