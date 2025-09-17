from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.user import User
from models.book import Book, Issue

librarian_bp = Blueprint("librarian", __name__, url_prefix="/librarian")

@librarian_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role != "librarian":
        return "Unauthorized", 403

    students = User.query.filter_by(role="student").all()
    books = Book.query.all()
    issues = Issue.query.all()

    return render_template(
        "librarian_dashboard.html",
        students=students,
        books=books,
        issues=issues
    )
