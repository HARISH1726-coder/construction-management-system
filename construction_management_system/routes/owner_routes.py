from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app import db
from models.project_model import Project
from models.task_model import Task
from models.material_model import Material
from models.progress_model import ProgressUpdate

owner_bp = Blueprint('owner', __name__)

def owner_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'owner':
            flash('You do not have permission to access that page.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@owner_bp.route('/')
@login_required
@owner_required
def dashboard():
    projects = Project.query.filter_by(owner_id=current_user.id).all()
    return render_template('owner_dashboard.html', projects=projects)

@owner_bp.route('/project/<int:project_id>/progress')
@login_required
@owner_required
def project_progress(project_id):
    project = Project.query.get_or_404(project_id)
    if project.owner_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('owner.dashboard'))
        
    updates = ProgressUpdate.query.filter_by(project_id=project.id).order_by(ProgressUpdate.date.desc()).all()
    tasks = Task.query.filter_by(project_id=project.id).all()
    
    return render_template('project_progress.html', project=project, updates=updates, tasks=tasks)

@owner_bp.route('/project/<int:project_id>/expenses')
@login_required
@owner_required
def expense_details(project_id):
    project = Project.query.get_or_404(project_id)
    if project.owner_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('owner.dashboard'))
        
    materials = Material.query.filter_by(project_id=project.id).all()
    total_cost = sum(m.cost for m in materials)
    
    return render_template('expense_details.html', project=project, materials=materials, total_cost=total_cost)

@owner_bp.route('/project/<int:project_id>/contact')
@login_required
@owner_required
def communication(project_id):
    project = Project.query.get_or_404(project_id)
    if project.owner_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('owner.dashboard'))
        
    return render_template('communication.html', project=project)
