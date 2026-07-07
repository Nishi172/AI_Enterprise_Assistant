"""
conftest.py
===========

module contains the pytest fixtures for unit testing
"""

import pytest
from fastapi.testclient import TestClient

from app import app

@pytest.fixture(scope="class")
def client():
    """
    """
    return TestClient(app)