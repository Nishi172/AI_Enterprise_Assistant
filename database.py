# database.py

# ==========================
# Employee Mock Database
# ==========================

employees = {
    "1001": {
        "employee_id": "1001",
        "name": "Rahul Sharma",
        "department": "IT",
        "designation": "Software Engineer",
        "email": "rahul.sharma@company.com",
        "phone": "9876543210",
        "location": "Mumbai",
        "manager": "Amit Verma"
    },
    "1002": {
        "employee_id": "1002",
        "name": "Priya Singh",
        "department": "HR",
        "designation": "HR Executive",
        "email": "priya.singh@company.com",
        "phone": "9876543211",
        "location": "Pune",
        "manager": "Neha Kapoor"
    },
    "1003": {
        "employee_id": "1003",
        "name": "Aman Gupta",
        "department": "Finance",
        "designation": "Financial Analyst",
        "email": "aman.gupta@company.com",
        "phone": "9876543212",
        "location": "Bangalore",
        "manager": "Rohit Jain"
    }
}


# ==========================
# Ticket Mock Database
# ==========================

tickets = []


# ==========================
# Reports Mock Database
# ==========================

reports = {
    "sales": {
        "report_name": "Monthly Sales Report",
        "month": "July",
        "total_sales": "₹18,50,000",
        "top_region": "West Zone",
        "status": "Generated"
    },
    "employee": {
        "report_name": "Employee Performance Report",
        "top_performer": "Rahul Sharma",
        "status": "Generated"
    }
}


# ==================================================
# Database Helper Functions
# ==================================================

def get_employee(employee_id: str):
    """
    Return employee details by employee ID.
    """
    return employees.get(employee_id)


def add_ticket(ticket: dict):
    """
    Add a newly created ticket to the ticket list.
    """
    tickets.append(ticket)


def get_all_tickets():
    """
    Return all tickets.
    """
    return tickets


def get_sales_report():
    """
    Return the mock sales report.
    """
    return reports["sales"]


def get_employee_report():
    """
    Return the mock employee report.
    """
    return reports["employee"]