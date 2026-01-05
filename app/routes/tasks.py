from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/')
def view_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    tasks = Task.query.all()
    return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add', methods=["POST"])
def add_task():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    title = request.form.get('title')
    if title and title.strip():  # Added check for empty/whitespace-only titles
        new_task = Task(title=title.strip(), status='Pending')
        db.session.add(new_task)
        db.session.commit()
        flash('Task added successfully', 'success')
    else:
        flash('Task title cannot be empty', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/toggle/<int:task_id>', methods=["POST"])  # Fixed: Added missing '>' in route
def toggle_status(task_id):
    if 'user' not in session:  # Added authentication check
        return redirect(url_for('auth.login'))
    
    task = Task.query.get(task_id)
    if task:
        # Fixed: Changed '==' (comparison) to '=' (assignment)
        if task.status == 'Pending':
            task.status = 'Working'
        elif task.status == 'Working':
            task.status = 'Done'
        else:
            task.status = 'Pending'

        db.session.commit()
        flash('Task status updated', 'success')
    else:
        flash('Task not found', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/clear', methods=["POST"])
def clear_tasks():
    if 'user' not in session:  # Added authentication check
        return redirect(url_for('auth.login'))
    
    try:
        # Safer alternative to delete all tasks
        Task.query.delete()
        db.session.commit()
        flash('All tasks cleared', 'info')
    except Exception as e:
        db.session.rollback()
        flash('Error clearing tasks', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

# Additional useful routes you might want to add:

@tasks_bp.route('/delete/<int:task_id>', methods=["POST"])
def delete_task(task_id):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    task = Task.query.get(task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
        flash('Task deleted successfully', 'success')
    else:
        flash('Task not found', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/edit/<int:task_id>', methods=["POST"])
def edit_task(task_id):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    task = Task.query.get(task_id)
    new_title = request.form.get('title')
    
    if task and new_title and new_title.strip():
        task.title = new_title.strip()
        db.session.commit()
        flash('Task updated successfully', 'success')
    else:
        flash('Invalid task or title', 'error')
    
    return redirect(url_for('tasks.view_tasks'))