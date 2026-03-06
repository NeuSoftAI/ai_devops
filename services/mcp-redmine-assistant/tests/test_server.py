import os
import sys
from pathlib import Path

import pytest


SERVICE_DIR = Path(__file__).resolve().parents[1]
if str(SERVICE_DIR) not in sys.path:
    sys.path.insert(0, str(SERVICE_DIR))

import server


@pytest.mark.asyncio
async def test_redmine_health_check_missing_env(monkeypatch):
    monkeypatch.delenv("REDMINE_BASE_URL", raising=False)
    monkeypatch.delenv("REDMINE_API_KEY", raising=False)

    result = await server.redmine_health_check()

    assert result["ok"] is False
    assert "Missing REDMINE_BASE_URL" in result["message"]


@pytest.mark.asyncio
async def test_redmine_update_issue_no_fields():
    result = await server.redmine_update_issue(issue_id=1)
    assert result["ok"] is True
    assert result["message"] == "No updates provided"


@pytest.mark.asyncio
async def test_redmine_add_note_calls_request(monkeypatch):
    async def fake_request(method, path, params=None, body=None):
        return {"ok": True, "method": method, "path": path, "body": body}

    monkeypatch.setattr(server, "request", fake_request)
    result = await server.redmine_add_note(issue_id=12, note="hello")

    assert result["ok"] is True
    assert result["method"] == "PUT"
    assert result["path"] == "/issues/12.json"
    assert result["body"]["issue"]["notes"] == "hello"
