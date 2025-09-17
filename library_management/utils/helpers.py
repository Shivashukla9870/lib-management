from datetime import datetime

def calculate_penalty(due_date, return_date):
    """
    Calculate penalty for late book return.
    - If returned late → ₹2 per day
    - If not returned yet and overdue → ₹2 per day till today
    - Else 0
    """
    today = datetime.utcnow()

    if return_date:
        if return_date > due_date:
            days_late = (return_date - due_date).days
            return days_late * 2
        return 0
    else:
        if today > due_date:
            days_late = (today - due_date).days
            return days_late * 2
        return 0
