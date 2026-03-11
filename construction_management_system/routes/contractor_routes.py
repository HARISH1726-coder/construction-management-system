from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from functools import wraps
import os
from werkzeug.utils import secure_filename
from app import db
from models.project_model import Project
from models.task_model import Task
from models.material_model import Material
from models.progress_model import ProgressUpdate
from forms import TaskForm, MaterialForm

contractor_bp = Blueprint('contractor', __name__)

def contractor_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'contractor':
            flash('You do not have permission to access that page.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@contractor_bp.route('/')
@login_required
@contractor_required
def dashboard():
    projects = Project.query.filter_by(contractor_id=current_user.id).all()
    return render_template('contractor_dashboard.html', projects=projects)

@contractor_bp.route('/project/<int:project_id>/tasks', methods=['GET', 'POST'])
@login_required
@contractor_required
def task_updates(project_id):
    project = Project.query.get_or_404(project_id)
    if project.contractor_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('contractor.dashboard'))
    
    tasks = Task.query.filter_by(project_id=project.id).all()
    form = TaskForm()
    if form.validate_on_submit():
        task = Task(project_id=project.id, task_name=form.task_name.data, status=form.status.data)
        db.session.add(task)
        db.session.commit()
        flash('Task added successfully.', 'success')
        return redirect(url_for('contractor.task_updates', project_id=project.id))
        
    return render_template('task_updates.html', project=project, tasks=tasks, form=form)

@contractor_bp.route('/task/<int:task_id>/update', methods=['POST'])
@login_required
@contractor_required
def update_task_status(task_id):
    task = Task.query.get_or_404(task_id)
    if task.project.contractor_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('contractor.dashboard'))
    
    status = request.form.get('status')
    if status in ['Pending', 'In Progress', 'Completed']:
        task.status = status
        db.session.commit()
        flash('Task status updated.', 'success')
    return redirect(url_for('contractor.task_updates', project_id=task.project_id))

@contractor_bp.route('/project/<int:project_id>/materials', methods=['GET', 'POST'])
@login_required
@contractor_required
def material_management(project_id):
    project = Project.query.get_or_404(project_id)
    if project.contractor_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('contractor.dashboard'))
    
    materials = Material.query.filter_by(project_id=project.id).all()
    form = MaterialForm()
    if form.validate_on_submit():
        material = Material(project_id=project.id, material_name=form.material_name.data, quantity=form.quantity.data, cost=form.cost.data)
        db.session.add(material)
        db.session.commit()
        flash('Material added successfully.', 'success')
        return redirect(url_for('contractor.material_management', project_id=project.id))
        
    return render_template('material_management.html', project=project, materials=materials, form=form)

@contractor_bp.route('/project/<int:project_id>/progress', methods=['GET', 'POST'])
@login_required
@contractor_required
def update_progress(project_id):
    project = Project.query.get_or_404(project_id)
    if project.contractor_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('contractor.dashboard'))
        
    updates = ProgressUpdate.query.filter_by(project_id=project.id).order_by(ProgressUpdate.date.desc()).all()
    
    if request.method == 'POST':
        description = request.form.get('description')
        if not description:
            flash('Description is required.', 'danger')
            return redirect(url_for('contractor.update_progress', project_id=project.id))
            
        filename = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '':
                filename = secure_filename(file.filename)
                
                # Make sure the upload folder exists
                upload_dir = current_app.config['UPLOAD_FOLDER']
                if not os.path.exists(upload_dir):
                    os.makedirs(upload_dir)
                    
                file_path = os.path.join(upload_dir, filename)
                file.save(file_path)
                
        progress = ProgressUpdate(project_id=project.id, description=description, image=filename)
        db.session.add(progress)
        
        # update project status if provided
        new_status = request.form.get('project_status')
        if new_status and new_status != project.status:
            project.status = new_status
            
        db.session.commit()
        flash('Progress updated successfully.', 'success')
        return redirect(url_for('contractor.update_progress', project_id=project.id))
        
    return render_template('update_progress.html', project=project, updates=updates)
