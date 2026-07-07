"""
actions.py
==========
@author: bhuvadnishigandha@gmail.com

module contains the operation on users's query
"""

from config import logger
from database import (
    add_ticket,
    get_employee,
    get_employee_report,
    get_sales_report,
    tickets,
)


# ----------------------------
# Employee Lookup
# ----------------------------
def fetch_employee(employee_id: str):
    """
    Fetch employee details by employee ID.
    """
    logger.info("Fetching employee: %s", employee_id)
    employee = get_employee(employee_id)

    if not employee:
        return {
            "success": False,
            "message": f"Employee with ID {employee_id} not found.",
        }

    return {"success": True, "employee": employee}


# ----------------------------
# Create Support Ticket
# ----------------------------
def create_ticket(issue: str):
    """
    Create a mock IT support ticket.
    """

    if not issue or issue.strip() == "":
        return {"success": False, "message": "Issue description is required."}

    ticket_id = f"INC{1000 + len(tickets) + 1}"

    ticket = {"ticket_id": ticket_id, "issue": issue, "status": "Open"}

    add_ticket(ticket)
    logger.info("Ticket created successfully.")

    return {
        "success": True,
        "message": "Ticket created successfully.",
        "ticket": ticket,
    }


# ----------------------------
# Generate Sales Report
# ----------------------------
def generate_sales_report():
    """
    Return mock sales report.
    """

    report = get_sales_report()

    return {"success": True, "report": report}


# ----------------------------
# Generate Employee Report
# ----------------------------
def generate_employee_report():
    """
    Return mock employee performance report.
    """

    report = get_employee_report()

    return {"success": True, "report": report}


# ----------------------------
# List All Tickets
# ----------------------------
def get_all_tickets():
    """
    Return all created tickets.
    """

    return {"success": True, "total_tickets": len(tickets), "tickets": tickets}
