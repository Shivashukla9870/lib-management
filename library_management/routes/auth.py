from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from app import db
from models.user import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

# ---- LOGIN ----
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash("Login successful!", "success")

            if user.role == "librarian":
                return redirect(url_for("librarian.dashboard"))
            else:
                return redirect(url_for("student.dashboard"))
        else:
            flash("Invalid username or password", "danger")

    return render_template("login.html")

# ---- LOGOUT ----
@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("Logged out successfully!", "info")
    return redirect(url_for("auth.login"))

# ---- SEED USERS ---- (for demo only)
@auth_bp.route("/seed_users")
def seed_users():
    if not User.query.filter_by(username="librarian").first():
        librarian = User(
            username="librarian",
            password=generate_password_hash("librarian123"),
            role="librarian"
        )
        student1 = User(
            username="student1",
            password=generate_password_hash("student123"),
            role="student"
        )
        student2 = User(
            username="student2",
            password=generate_password_hash("student123"),
            role="student"
        )
        db.session.add_all([librarian, student1, student2])
        db.session.commit()
        return "✅ Demo users created!"
    return "⚠️ Users already exist."
