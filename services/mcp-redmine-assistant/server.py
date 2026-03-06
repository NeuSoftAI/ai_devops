"""
MCP Redmine Assistant Server
将 Redmine 工单能力封装为 MCP 工具，并可作为 workitem-adapter 的参考实现。
"""

import os
from pathlib import Path
from typing import Any, Dict, Optional

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP

SERVICE_DIR = Path(__file__).resolve().parent
load_dotenv(SERVICE_DIR / ".env")
load_dotenv()

mcp = FastMCP("redmine-assistant")


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} 环境变量未设置")
    return value


def get_base_url() -> str:
    return get_required_env("REDMINE_BASE_URL").rstrip("/")


def get_timeout() -> float:
    return float(os.getenv("REQUEST_TIMEOUT", "30"))


def headers() -> Dict[str, str]:
    return {
        "X-Redmine-API-Key": get_required_env("REDMINE_API_KEY"),
        "Content-Type": "application/json",
    }


def normalize_exception(error: Exception) -> Dict[str, Any]:
    if isinstance(error, httpx.TimeoutException):
        return {"ok": False, "error_code": "WORKITEM_TIMEOUT_ERROR", "message": str(error)}
    if isinstance(error, httpx.HTTPStatusError):
        status_code = error.response.status_code
        if status_code == 401:
            code = "WORKITEM_AUTH_ERROR"
        elif status_code == 404:
            code = "WORKITEM_NOT_FOUND"
        elif status_code == 429:
            code = "WORKITEM_RATE_LIMIT_ERROR"
        else:
            code = "WORKITEM_HTTP_ERROR"
        return {
            "ok": False,
            "error_code": code,
            "status_code": status_code,
            "message": str(error),
        }
    return {"ok": False, "error_code": "WORKITEM_ADAPTER_ERROR", "message": str(error)}


async def request(method: str, path: str, params: Optional[Dict[str, Any]] = None, body: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    url = f"{get_base_url()}{path}"
    try:
        async with httpx.AsyncClient() as client:
            response = await client.request(method, url, headers=headers(), params=params, json=body, timeout=get_timeout())
            response.raise_for_status()
            if not response.text:
                return {"ok": True}
            return response.json()
    except Exception as error:
        return normalize_exception(error)


@mcp.tool()
async def redmine_health_check() -> Dict[str, Any]:
    """检查 Redmine 连接健康状态与关键环境变量配置。"""
    checks: Dict[str, Any] = {
        "service": "mcp-redmine-assistant",
        "base_url_configured": bool(os.getenv("REDMINE_BASE_URL")),
        "api_key_configured": bool(os.getenv("REDMINE_API_KEY")),
    }
    if not checks["base_url_configured"] or not checks["api_key_configured"]:
        checks["ok"] = False
        checks["message"] = "Missing REDMINE_BASE_URL or REDMINE_API_KEY"
        return checks

    result = await request("GET", "/users/current.json")
    checks["upstream_check"] = result
    checks["ok"] = bool(result.get("ok", True))
    return checks


@mcp.tool()
async def redmine_get_issue(issue_id: int, include: Optional[str] = None) -> Dict[str, Any]:
    """根据工单 ID 获取单个 Redmine 工单详情。"""
    params = {}
    if include:
        params["include"] = include
    return await request("GET", f"/issues/{issue_id}.json", params=params)


@mcp.tool()
async def redmine_list_issues(project_id: Optional[int] = None, status_id: Optional[str] = None, assigned_to_id: Optional[str] = None, limit: int = 25, offset: int = 0) -> Dict[str, Any]:
    """按项目、状态、负责人等条件分页查询工单列表。"""
    params: Dict[str, Any] = {"limit": limit, "offset": offset}
    if project_id is not None:
        params["project_id"] = project_id
    if status_id is not None:
        params["status_id"] = status_id
    if assigned_to_id is not None:
        params["assigned_to_id"] = assigned_to_id
    return await request("GET", "/issues.json", params=params)


@mcp.tool()
async def redmine_create_issue(project_id: int, subject: str, description: Optional[str] = None, tracker_id: Optional[int] = None, priority_id: Optional[int] = None, assigned_to_id: Optional[int] = None) -> Dict[str, Any]:
    """在指定项目下创建新的 Redmine 工单。"""
    issue: Dict[str, Any] = {
        "project_id": project_id,
        "subject": subject,
    }
    if description:
        issue["description"] = description
    if tracker_id is not None:
        issue["tracker_id"] = tracker_id
    if priority_id is not None:
        issue["priority_id"] = priority_id
    if assigned_to_id is not None:
        issue["assigned_to_id"] = assigned_to_id
    return await request("POST", "/issues.json", body={"issue": issue})


@mcp.tool()
async def redmine_update_issue(issue_id: int, subject: Optional[str] = None, description: Optional[str] = None, status_id: Optional[int] = None, priority_id: Optional[int] = None, assigned_to_id: Optional[int] = None, notes: Optional[str] = None) -> Dict[str, Any]:
    """更新工单字段（标题、描述、状态、优先级、指派人或备注）。"""
    issue: Dict[str, Any] = {}
    if subject is not None:
        issue["subject"] = subject
    if description is not None:
        issue["description"] = description
    if status_id is not None:
        issue["status_id"] = status_id
    if priority_id is not None:
        issue["priority_id"] = priority_id
    if assigned_to_id is not None:
        issue["assigned_to_id"] = assigned_to_id
    if notes is not None:
        issue["notes"] = notes
    if not issue:
        return {"ok": True, "message": "No updates provided"}
    return await request("PUT", f"/issues/{issue_id}.json", body={"issue": issue})


@mcp.tool()
async def redmine_add_note(issue_id: int, note: str) -> Dict[str, Any]:
    """给指定工单追加一条评论/备注。"""
    return await request("PUT", f"/issues/{issue_id}.json", body={"issue": {"notes": note}})


@mcp.tool()
async def redmine_transition_issue(issue_id: int, status_id: int, note: Optional[str] = None) -> Dict[str, Any]:
    """执行工单状态流转，并可附带流转说明。"""
    issue: Dict[str, Any] = {"status_id": status_id}
    if note:
        issue["notes"] = note
    return await request("PUT", f"/issues/{issue_id}.json", body={"issue": issue})


@mcp.tool()
async def redmine_get_project(project_id: int) -> Dict[str, Any]:
    """查询 Redmine 项目信息（名称、标识等元数据）。"""
    return await request("GET", f"/projects/{project_id}.json")


if __name__ == "__main__":
    host = os.getenv("MCP_HOST", "127.0.0.1")
    port = int(os.getenv("MCP_PORT", "8020"))
    mcp.run(transport="sse", host=host, port=port)
