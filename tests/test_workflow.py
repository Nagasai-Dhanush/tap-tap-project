import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.workflow import AutonomousCodingWorkflow


def test_workflow_generates_result():
    workflow = AutonomousCodingWorkflow()
    result = workflow.run("Create a simple function that returns 42")
    assert result["status"] in {"executed", "tested", "mocked"}
    assert "code" in result
    assert "summary" in result
    assert "tests" in result


def test_default_workflow_validation_passes():
    workflow = AutonomousCodingWorkflow()
    result = workflow.run("Create a simple function that returns 42")
    assert result["validation"]["passed"] is True
