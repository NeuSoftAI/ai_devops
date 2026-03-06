from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class DesignAdapter(ABC):
    @abstractmethod
    def extract_file_key(self, source_url: str) -> str:
        pass

    @abstractmethod
    def extract_node_id(self, source_url: str) -> Optional[str]:
        pass

    @abstractmethod
    async def get_file(self, file_key: str, options: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def get_nodes(self, file_key: str, node_ids: str, options: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def render_images(self, file_key: str, node_ids: str, options: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def fetch_binary(self, url: str) -> bytes:
        pass
