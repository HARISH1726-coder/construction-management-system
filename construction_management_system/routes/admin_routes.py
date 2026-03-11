from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app import db, bcrypt
from models.user_model import User
from models.project_model import Project
from models.task_model import Task
from models.material_model import Material
from forms import UserForm, ProjectForm

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('You do not have permission to access that page.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    users_count = User.query.count()
    projects_count = Project.query.count()
    active_projects = Project.query.filter(Project.status != 'Completed').count()
    return render_template('admin_dashboard.html', users=users_count, projects=projects_count, active=active_projects)

@admin_bp.route('/users', methods=['GET', 'POST'])
@login_required
@admin_required
def manage_users():
    users = User.query.all()
    form = UserForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8') if form.password.data else bcrypt.generate_password_hash('default123').decode('utf-8')
        user = User(name=form.name.data, email=form.email.data, password=hashed_password, role=form.role.data)
        db.session.add(user)
        db.session.commit()
        flash('User added successfully!', 'success')
        return redirect(url_for('admin.manage_users'))
    return render_template('manage_users.html', users=users, form=form)

@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        flash('You cannot delete your own account!', 'danger')
        return redirect(url_for('admin.manage_users'))
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully!', 'success')
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/projects', methods=['GET', 'POST'])
@login_required
@admin_required
def manage_projects():
    projects = Project.query.all()
    form = ProjectForm()
    form.owner_id.choices = [(u.id, u.name) for u in User.query.filter_by(role='owner').all()]
    # Contractor is optional, we will handle empty contractor selections
    contractors = [(u.id, u.name) for u in User.query.filter_by(role='contractor').all()]
    contractors.insert(0, (-1, "No Contractor Assigned"))
    form.contractor_id.choices = contractors

    if form.validate_on_submit():
        contractor = None if form.contractor_id.data == -1 else form.contractor_id.data
        project = Project(
            project_name=form.project_name.data,
            owner_id=form.owner_id.data,
            contractor_id=contractor,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            status=form.status.data
        )
        db.session.add(project)
        db.session.commit()
        flash('Project created successfully!', 'success')
        return redirect(url_for('admin.manage_projects'))
    
    return render_template('manage_projects.html', projects=projects, form=form)

@admin_bp.route('/projects/delete/<int:project_id>', methods=['POST'])
@login_required
@admin_required
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)
    db.session.delete(project)
    db.session.commit()
    flash('Project deleted successfully!', 'success')
    return redirect(url_for('admin.manage_projects'))

@admin_bp.route('/reports')
@login_required
@admin_required
def reports():
    projects = Project.query.all()
    return render_template('reports.html', projects=projects)
