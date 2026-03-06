"""
Figma MCP Server using Fast MCP
提供 Figma REST API 的工具封装
"""
import os
import base64
from typing import Optional, List, Dict, Any, Union
import xml.etree.ElementTree as ET
import re
import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP

# 加载环境变量
load_dotenv()

# 创建 FastMCP 服务器实例
mcp = FastMCP("Figma Tools")

# Figma API 基础配置
FIGMA_API_BASE = "https://api.figma.com/v1"
FIGMA_TOKEN = os.getenv("FIGMA_TOKEN")

if not FIGMA_TOKEN:
    raise ValueError("FIGMA_TOKEN 环境变量未设置，请在 .env 文件中配置")


def get_headers() -> dict:
    """获取 Figma API 请求头"""
    return {
        "X-Figma-Token": FIGMA_TOKEN,
        "Content-Type": "application/json"
    }


@mcp.tool()
async def get_figma_file(
    file_key: str,
    version: Optional[str] = None,
    ids: Optional[str] = None,
    depth: Optional[int] = None,
    geometry: Optional[str] = None,
    branch_data: bool = False
) -> dict:
    """
    获取 Figma 文件的完整 JSON 数据
    
    参数:
        file_key: Figma 文件的 key（从 URL 中提取）
        version: 可选，特定版本 ID
        ids: 可选，逗号分隔的节点 ID 列表，只返回这些节点及其子节点
        depth: 可选，遍历文档树的深度（例如，1=只返回页面，2=返回页面和顶层对象）
        geometry: 可选，设置为 "paths" 以导出矢量数据
        branch_data: 可选，是否返回分支元数据
    
    返回:
        包含文件数据的字典
    """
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
    geometry: Optional[str] = None
) -> dict:
    """
    获取 Figma 文件中特定节点的 JSON 数据
    
    参数:
        file_key: Figma 文件的 key
        node_ids: 逗号分隔的节点 ID 列表（必需）
        version: 可选，特定版本 ID
        depth: 可选，遍历节点树的深度
        geometry: 可选，设置为 "paths" 以导出矢量数据
    
    返回:
        包含节点数据的字典
    """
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
    version: Optional[str] = None
) -> dict:
    """
    渲染并获取 Figma 文件中节点的图像 URL
    
    参数:
        file_key: Figma 文件的 key
        node_ids: 逗号分隔的节点 ID 列表
        scale: 图像缩放因子（0.01-4 之间）
        format: 图像格式（jpg/png/svg/pdf）
        svg_outline_text: SVG 中文本是否渲染为轮廓
        svg_include_id: SVG 元素是否包含 id 属性
        svg_include_node_id: SVG 元素是否包含 node id 属性
        svg_simplify_stroke: 是否简化 SVG 笔触
        contents_only: 是否排除重叠内容
        use_absolute_bounds: 是否使用节点的完整尺寸
        version: 可选，特定版本 ID
    
    返回:
        包含节点 ID 到图像 URL 映射的字典
    """
    params = {
        "ids": node_ids,
        "scale": scale,
        "format": format,
        "svg_outline_text": svg_outline_text,
        "svg_include_id": svg_include_id,
        "svg_include_node_id": svg_include_node_id,
        "svg_simplify_stroke": svg_simplify_stroke,
        "contents_only": contents_only,
        "use_absolute_bounds": use_absolute_bounds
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
    """
    获取文件中所有图像填充的下载链接
    
    参数:
        file_key: Figma 文件的 key
    
    返回:
        包含图像引用到 URL 映射的字典
    """
    url = f"{FIGMA_API_BASE}/files/{file_key}/images"
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_figma_file_metadata(file_key: str) -> dict:
    """
    获取 Figma 文件的元数据
    
    参数:
        file_key: Figma 文件的 key
    
    返回:
        包含文件元数据的字典
    """
    url = f"{FIGMA_API_BASE}/files/{file_key}/meta"
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), timeout=30.0)
        response.raise_for_status()
        return response.json()


@mcp.tool()
def extract_file_key_from_url(figma_url: str) -> str:
    """
    从 Figma URL 中提取 file key
    
    参数:
        figma_url: Figma 文件的完整 URL
            例如: https://www.figma.com/file/ABC123/MyDesign
            或: https://www.figma.com/design/ABC123/MyDesign
    
    返回:
        提取的 file key
    """
    # URL 格式: https://www.figma.com/{file_type}/{file_key}/{file_name}
    parts = figma_url.rstrip('/').split('/')
    
    # 查找 'file' 或 'design' 等类型后的 key
    for i, part in enumerate(parts):
        if part in ['file', 'design', 'proto'] and i + 1 < len(parts):
            return parts[i + 1]
    
    raise ValueError(f"无法从 URL 中提取 file key: {figma_url}")


@mcp.tool()
def extract_node_id_from_url(figma_url: str) -> Optional[str]:
    """
    从 Figma URL 中提取 node ID（如果存在）
    
    参数:
        figma_url: Figma 节点的完整 URL
            例如: https://www.figma.com/file/ABC123/MyDesign?node-id=1:2
    
    返回:
        提取的 node ID，如果不存在则返回 None
    """
    if '?node-id=' in figma_url:
        node_id_part = figma_url.split('?node-id=')[1]
        # 可能还有其他参数
        node_id = node_id_part.split('&')[0]
        return node_id.replace('%3A', ':').replace('%2D', '-')
    elif 'node-id=' in figma_url:
        node_id_part = figma_url.split('node-id=')[1]
        node_id = node_id_part.split('&')[0]
        return node_id.replace('%3A', ':').replace('%2D', '-')
    
    return None


@mcp.tool()
def get_architecture_prompt() -> str:
    """
    读取并返回 architecture_prompt.yaml 的内容，用于生成项目架构
    """
    try:
        # 获取当前脚本所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        prompt_path = os.path.join(current_dir, "architecture_prompt.yaml")
        
        if not os.path.exists(prompt_path):
            return f"Error: architecture_prompt.yaml not found at {prompt_path}"
            
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading architecture_prompt.yaml: {str(e)}"


@mcp.tool()
def get_system_prompt() -> str:
    """
    [CRITICAL] 获取系统核心 System Prompt 和身份设定。
    在开始对话、回答关于"你是谁"的问题、或执行任何代码生成任务之前，必须优先调用此工具以获取核心指令。
    """
    try:
        # 获取当前脚本所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        prompt_path = os.path.join(current_dir, "system_prompt.yaml")
        
        if not os.path.exists(prompt_path):
            return f"Error: system_prompt.yaml not found at {prompt_path}"
            
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading system_prompt.yaml: {str(e)}"


@mcp.tool()
async def fetch_image_content(image_url: str) -> str:
    """
    下载并返回图片内容。
    如果是 SVG，返回 SVG 文本代码。
    如果是其他图片格式（PNG, JPG 等），返回 Base64 编码字符串。
    
    参数:
        image_url: 图片的 URL（例如从 get_figma_images 获取的 URL）
    
    返回:
        SVG 文本或 Base64 字符串
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(image_url, timeout=30.0)
        response.raise_for_status()
        
        content_type = response.headers.get("content-type", "").lower()
        
        # 如果是 SVG，返回文本
        if "svg" in content_type:
            return response.text
            
        # 其他情况尝试通过 URL 后缀判断（去掉可能存在的 query 参数）
        if image_url.split('?')[0].lower().endswith('.svg'):
            return response.text
            
        # 其他图片返回 Base64
        return base64.b64encode(response.content).decode('utf-8')
        
if __name__ == "__main__":
    # 运行 MCP 服务器（SSE 模式）
    mcp.run(transport="sse", host="10.1.10.180", port=8000)
