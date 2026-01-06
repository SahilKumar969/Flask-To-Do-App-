from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/')
def view_tasks():
    # FIXED: Changed from 'user_id' to 'user' to match auth.py
    if 'user' not in session:
        flash('Please login to view tasks', 'warning')
        return redirect(url_for('auth.login'))
    
    tasks = Task.query.order_by(Task.id.desc()).all()
    return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add', methods=["POST"])
def add_task():
    # FIXED: Changed from 'user_id' to 'user'
    if 'user' not in session:
        flash('Please login to add tasks', 'warning')
        return redirect(url_for('auth.login'))
    
    title = request.form.get('title')
    if title and title.strip():
        if len(title.strip()) > 200:
            flash('Task title is too long (max 200 characters)', 'error')
        else:
            new_task = Task(title=title.strip(), status='Pending')
            db.session.add(new_task)
            try:
                db.session.commit()
                flash('Task added successfully', 'success')
            except Exception as e:
                db.session.rollback()
                flash('Error adding task to database', 'error')
    else:
        flash('Task title cannot be empty', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/toggle/<int:task_id>', methods=["POST"])
def toggle_status(task_id):
    # FIXED: Changed from 'user_id' to 'user'
    if 'user' not in session:
        flash('Please login to update tasks', 'warning')
        return redirect(url_for('auth.login'))
    
    task = Task.query.get_or_404(task_id)
    if task:
        if task.status == 'Pending':
            task.status = 'Working'
        elif task.status == 'Working':
            task.status = 'Done'
        else:
            task.status = 'Pending'
        
        try:
            db.session.commit()
            flash('Task status updated', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error updating task status', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/clear', methods=["POST"])
def clear_tasks():
    # FIXED: Changed from 'user_id' to 'user'
    if 'user' not in session:
        flash('Please login to clear tasks', 'warning')
        return redirect(url_for('auth.login'))
    
    try:
        num_deleted = Task.query.delete()
        db.session.commit()
        flash(f'Cleared {num_deleted} tasks', 'info')
    except Exception as e:
        db.session.rollback()
        flash('Error clearing tasks', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/delete/<int:task_id>', methods=["POST"])
def delete_task(task_id):
    # FIXED: Changed from 'user_id' to 'user'
    if 'user' not in session:
        flash('Please login to delete tasks', 'warning')
        return redirect(url_for('auth.login'))
    
    task = Task.query.get(task_id)
    if task:
        try:
            db.session.delete(task)
            db.session.commit()
            flash('Task deleted successfully', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error deleting task', 'error')
    else:
        flash('Task not found', 'error')
    
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/edit/<int:task_id>', methods=["POST"])
def edit_task(task_id):
    # FIXED: Changed from 'user_id' to 'user'
    if 'user' not in session:
        flash('Please login to edit tasks', 'warning')
        return redirect(url_for('auth.login'))
    
    task = Task.query.get(task_id)
    new_title = request.form.get('title')
    
    if task and new_title and new_title.strip():
        if len(new_title.strip()) > 200:
            flash('Task title is too long (max 200 characters)', 'error')
        else:
            task.title = new_title.strip()
            try:
                db.session.commit()
                flash('Task updated successfully', 'success')
            except Exception as e:
                db.session.rollback()
                flash('Error updating task', 'error')
    else:
        flash('Invalid task or title', 'error')
    
    return redirect(url_for('tasks.view_tasks'))