from pathlib import Path


WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/taskbounty-scout.yml"


def test_taskbounty_candidate_issue_requires_agent_api_access():
    workflow = WORKFLOW.read_text()

    assert "TASKBOUNTY_HAS_API_ACCESS=true" in workflow
    assert "TASKBOUNTY_HAS_API_ACCESS=false" in workflow
    assert '[ "${TASKBOUNTY_HAS_API_ACCESS:-false}" != "true" ]' in workflow
