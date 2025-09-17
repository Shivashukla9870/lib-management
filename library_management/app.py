# app.py
from flask import Flask
from models import db, login_manager
from routes.auth import auth_bp
from routes.librarian import librarian_bp
from routes.student import student_bp

app = Flask(__name__)
app.config.from_object("config.Config")

# Initialize extensions
db.init_app(app)
login_manager.init_app(app)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(librarian_bp)
app.register_blueprint(student_bp)

# Create database tables
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
