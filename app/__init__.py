from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Fixed typo here

    db.init_app(app)  # Fixed: changed __init__(app) to init_app(app)

    # Assuming you have separate files for auth and tasks
    from app.routes.auth import auth_bp
    from app.routes.tasks import tasks_bp  # Fixed: changed from auth to tasks
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)

    return app