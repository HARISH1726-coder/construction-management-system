from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, DateField, IntegerField, FloatField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional
from models.user_model import User

class RegistrationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    role = SelectField('Role', choices=[('admin', 'Admin'), ('contractor', 'Contractor'), ('owner', 'House Owner')], validators=[DataRequired()])
    submit = SubmitField('Sign Up')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('That email is already taken. Please choose a different one.')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class UserForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password (leave blank if editing and not changing)', validators=[Optional(), Length(min=6)])
    role = SelectField('Role', choices=[('admin', 'Admin'), ('contractor', 'Contractor'), ('owner', 'House Owner')], validators=[DataRequired()])
    submit = SubmitField('Save User')

class ProjectForm(FlaskForm):
    project_name = StringField('Project Name', validators=[DataRequired(), Length(min=2, max=150)])
    owner_id = SelectField('House Owner', coerce=int, validators=[DataRequired()])
    contractor_id = SelectField('Contractor', coerce=int, validate_choice=False) # Optional, can be empty
    start_date = DateField('Start Date', format='%Y-%m-%d', validators=[DataRequired()])
    end_date = DateField('End Date', format='%Y-%m-%d', validators=[Optional()])
    status = SelectField('Status', choices=[('Planning', 'Planning'), ('In Progress', 'In Progress'), ('Completed', 'Completed'), ('On Hold', 'On Hold')], validators=[DataRequired()])
    submit = SubmitField('Save Project')

class TaskForm(FlaskForm):
    task_name = StringField('Task Name', validators=[DataRequired(), Length(min=2, max=150)])
    status = SelectField('Status', choices=[('Pending', 'Pending'), ('In Progress', 'In Progress'), ('Completed', 'Completed')], validators=[DataRequired()])
    submit = SubmitField('Save Task')

class MaterialForm(FlaskForm):
    material_name = StringField('Material Name', validators=[DataRequired()])
    quantity = IntegerField('Quantity', validators=[DataRequired()])
    cost = FloatField('Cost', validators=[DataRequired()])
    submit = SubmitField('Add Material')
