"""
Figma MCP Server
提供 Figma REST API 的工具封装，并读取项目内标准化配置。
"""

import base64
import os
from pathlib import Path
from typing import Optional

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP


SERVICE_DIR = Path(__file__).resolve().parent
load_dotenv(SERVICE_DIR / ".env")
load_dotenv()

mcp = FastMCP("figma-tools")
FIGMA_API_BASE = os.getenv("FIGMA_API_BASE", "https://api.figma.com/v1")


def get_figma_token() -> str:
    token = os.getenv("FIGMA_TOKEN")
    if not token:
        raise ValueError("FIGMA_TOKEN 环境变量未设置，请在 services/mcp-figma-codegen/.env 中配置")
    return token


def get_headers() -> dict:
    return {
        "X-Figma-Token": get_figma_token(),
        "Content-Type": "application/json",
    }


def read_prompt_file(filename: str) -> str:
    path = SERVICE_DIR / "config" / filename
    if not path.exists():
        return f"Error: {filename} not found at {path}"
    return path.read_text(encoding="utf-8")


@mcp.tool()
async def get_figma_file(
    file_key: str,
    version: Optional[str] = None,
    ids: Optional[str] = None,
    depth: Optional[int] = None,
    geometry: Optional[str] = None,
    branch_data: bool = False,
) -> dict:
    params = {}
    if version:
        params["version"] = version
    if ids:
        params["ids"] = ids
    if depth is not None:
        params["depth"] = depth
    if geometry:
        params["geometry"] = geometry
    if branch_data:
        params["branch_data"] = "true"

    url = f"{FIGMA_API_BASE}/files/{file_key}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), params=params, timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_figma_file_nodes(
    file_key: str,
    node_ids: str,
    version: Optional[str] = None,
    depth: Optional[int] = None,
    geometry: Optional[str] = None,
) -> dict:
    params = {"ids": node_ids}
    if version:
        params["version"] = version
    if depth is not None:
        params["depth"] = depth
    if geometry:
        params["geometry"] = geometry

    url = f"{FIGMA_API_BASE}/files/{file_key}/nodes"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), params=params, timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_figma_images(
    file_key: str,
    node_ids: str,
    scale: float = 1.0,
    format: str = "png",
    svg_outline_text: bool = True,
    svg_include_id: bool = False,
    svg_include_node_id: bool = False,
    svg_simplify_stroke: bool = True,
    contents_only: bool = True,
    use_absolute_bounds: bool = False,
    version: Optional[str] = None,
) -> dict:
    params = {
        "ids": node_ids,
        "scale": scale,
        "format": format,
        "svg_outline_text": svg_outline_text,
        "svg_include_id": svg_include_id,
        "svg_include_node_id": svg_include_node_id,
        "svg_simplify_stroke": svg_simplify_stroke,
        "contents_only": contents_only,
        "use_absolute_bounds": use_absolute_bounds,
    }
    if version:
        params["version"] = version

    url = f"{FIGMA_API_BASE}/images/{file_key}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), params=params, timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_figma_image_fills(file_key: str) -> dict:
    url = f"{FIGMA_API_BASE}/files/{file_key}/images"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_figma_file_metadata(file_key: str) -> dict:
    url = f"{FIGMA_API_BASE}/files/{file_key}/meta"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
def extract_file_key_from_url(figma_url: str) -> str:
    parts = figma_url.rstrip("/").split("/")
    for i, part in enumerate(parts):
        if part in ["file", "design", "proto"] and i + 1 < len(parts):
            return parts[i + 1]
    raise ValueError(f"无法从 URL 中提取 file key: {figma_url}")


@mcp.tool()
def extract_node_id_from_url(figma_url: str) -> Optional[str]:
    if "?node-id=" in figma_url:
        node_id_part = figma_url.split("?node-id=")[1]
        node_id = node_id_part.split("&")[0]
        return node_id.replace("%3A", ":").replace("%2D", "-")
    if "node-id=" in figma_url:
        node_id_part = figma_url.split("node-id=")[1]
        node_id = node_id_part.split("&")[0]
        return node_id.replace("%3A", ":").replace("%2D", "-")
    return None


@mcp.tool()
def get_architecture_prompt() -> str:
    return read_prompt_file("architecture_prompt.yaml")


@mcp.tool()
def get_system_prompt() -> str:
    return read_prompt_file("system_prompt.yaml")


@mcp.tool()
async def fetch_image_content(image_url: str) -> str:
    async with httpx.AsyncClient() as client:
        response = await client.get(image_url, timeout=30.0)
        response.raise_for_status()

        content_type = response.headers.get("content-type", "").lower()
        if "svg" in content_type:
            return response.text
        if image_url.split("?")[0].lower().endswith(".svg"):
            return response.text
        return base64.b64encode(response.content).decode("utf-8")


if __name__ == "__main__":
    host = os.getenv("MCP_HOST", "127.0.0.1")
    port = int(os.getenv("MCP_PORT", "8030"))
    mcp.run(transport="sse", host=host, port=port)
