from fastapi import FastAPI, HTTPException

from actions import (
    create_ticket,
    fetch_employee,
    generate_employee_report,
    generate_sales_report,
)
from config import API_DESCRIPTION, API_TITLE, API_VERSION, logger
from llm import ask_llm
from models import AskRequest

app = FastAPI(title=API_TITLE, version=API_VERSION, description=API_DESCRIPTION)


@app.get("/")
def home():
    logger.info("Application started.")
    return {"message": "AI Enterprise Assistant is running."}


@app.post("/ask")
def ask(request: AskRequest):
    """

    **Arguments**:
        - request (AskRequest): _description_

    **Raises**:
        - HTTPException: _description_

    **Returns**:
        _type_: _description_
    """
    logger.info("Received request on /ask endpoint.")
    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    llm_response = ask_llm(question)

    intent = llm_response.get("intent")

    if intent == "employee_lookup":

        employee_id = llm_response.get("employee_id")

        if not employee_id:
            return {"success": False, "message": "Employee ID is missing."}

        return fetch_employee(employee_id)

    elif intent == "create_ticket":

        issue = llm_response.get("issue")

        if not issue:
            return {"success": False, "message": "Issue description is missing."}

        return create_ticket(issue)

    elif intent == "generate_sales_report":

        return generate_sales_report()

    elif intent == "generate_employee_report":

        return generate_employee_report()

    elif intent == "general_question":

        return {"success": True, "answer": llm_response.get("response")}

    return {"success": False, "message": "Unknown intent."}
