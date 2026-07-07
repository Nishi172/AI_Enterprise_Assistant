"""
test_app.py
===========
@author: bhuvadnishigandha@gmail.com

Unit tests for the AI Enterprise Assistant FastAPI application.
"""
from unittest.mock import patch


class TestAskAPI:
    """
    Test suite for the AI Enterprise Assistant '/ask' endpoint.
    """

    @patch("app.ask_llm")
    def test_employee_lookup(self, mock_llm, client):
        """
        Verify that the API successfully retrieves employee details when the LLM identifies the intent as 'employee_lookup'.
        """

        mock_llm.return_value = {
            "intent": "employee_lookup",
            "employee_id": "1001",
            "issue": "",
            "response": ""
        }

        response = client.post(
            "/ask",
            json={
                "question": "Show employee 1001"
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["success"] is True
        assert data["employee"]["employee_id"] == "1001"

    @patch("app.ask_llm")
    def test_create_ticket(self, mock_llm, client):
        """
        Verify that the API creates a support ticket when the LLM identifies the intent as 'create_ticket'.
        """

        mock_llm.return_value = {
            "intent": "create_ticket",
            "employee_id": "",
            "issue": "VPN not working",
            "response": ""
        }

        response = client.post(
            "/ask",
            json={
                "question": "Create ticket"
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["success"] is True
        assert data["ticket"]["status"] == "Open"

    @patch("app.ask_llm")
    def test_sales_report(self, mock_llm, client):
        """
        Verify that the API returns the sales report when the detected intent is 'generate_sales_report'.
        """

        mock_llm.return_value = {
            "intent": "generate_sales_report",
            "employee_id": "",
            "issue": "",
            "response": ""
        }

        response = client.post(
            "/ask",
            json={
                "question": "Generate sales report"
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["success"] is True
        assert data["report"]["report_name"] == "Monthly Sales Report"

    @patch("app.ask_llm")
    def test_employee_report(self, mock_llm, client):
        """
        Verify that the API returns the employee performance report when the detected intent is 'generate_employee_report'.
        """

        mock_llm.return_value = {
            "intent": "generate_employee_report",
            "employee_id": "",
            "issue": "",
            "response": ""
        }

        response = client.post(
            "/ask",
            json={
                "question": "Generate employee report"
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["success"] is True

    @patch("app.ask_llm")
    def test_general_question(self, mock_llm, client):
        """
        Verify that the API returns the LLM-generated response for a general question.
        """

        mock_llm.return_value = {
            "intent": "general_question",
            "employee_id": "",
            "issue": "",
            "response": "Python is a programming language."
        }

        response = client.post(
            "/ask",
            json={
                "question": "What is Python?"
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["success"] is True
        assert "Python" in data["answer"]

    def test_empty_question(self, client):
        """
        Verify that the API returns HTTP 400 when the
        request contains an empty question.
        """

        response = client.post(
            "/ask",
            json={
                "question": ""
            }
        )

        assert response.status_code == 400