"""
test_actyion.py
===============
module contains the unit test cases for action.

@author: bhuvadnishigandha@gmail.com
"""

import pytest

from actions import (
    fetch_employee,
    create_ticket,
    generate_sales_report,
    generate_employee_report,
)


class TestEmployeeActions:
    """
    Class represents the unit test cases for User questions.
    """
    def test_fetch_employee_success(self):
        """
        Test case to get employee details
        """
        result = fetch_employee("1001")

        assert result["success"] is True
        assert result["employee"]["employee_id"] == "1001"
        assert result["employee"]["name"] == "Rahul Sharma"

    def test_fetch_employee_not_found(self):
        """
        Test case to verify employee not found with provided id.
        """
        result = fetch_employee("9999")

        assert result["success"] is False
        assert result["message"] == "Employee with ID 9999 not found."


class TestTicketActions:
    """
    Class represents the unit test cases for tickets actions.
    """
    def test_create_ticket_success(self):
        """
        Test case to create ticket.
        """
        result = create_ticket("VPN not working")

        assert result["success"] is True
        assert result["ticket"]["status"] == "Open"
        assert result["ticket"]["issue"] == "VPN not working"

    def test_create_ticket_empty_issue(self):
        """
        Test case to create ticket without issue.
        """
        result = create_ticket("")

        assert result["success"] is False
        assert result["message"] == "Issue description is required."


class TestReportActions:
    """
    Class represents the test cases for Report Action
    """
    def test_generate_sales_report(self):
        """
        Test case to verifying report generating
        """
        result = generate_sales_report()

        assert result["success"] is True
        assert result["report"]["report_name"] == "Monthly Sales Report"

    def test_generate_employee_report(self):
        """
        Test case to verifying report generating
        """
        result = generate_employee_report()

        assert result["success"] is True
        assert result["report"]["report_name"] == "Employee Performance Report"