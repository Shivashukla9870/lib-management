from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.book import Book, Issue
from utils.helpers import calculate_penalty

student_bp = Blueprint("student", __name__, url_prefix="/student")

@student_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role != "student":
        return "Unauthorized", 403

    issues = Issue.query.filter_by(user_id=current_user.id).all()
    for issue in issues:
        issue.penalty = calculate_penalty(issue.due_date, issue.return_date)

    books = Book.query.all()

    return render_template(
        "student_dashboard.html",
        issues=issues,
        books=books
    )
