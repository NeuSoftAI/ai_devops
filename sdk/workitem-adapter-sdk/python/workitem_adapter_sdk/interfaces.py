from abc import ABC, abstractmethod
from typing import Any, Dict, List


class WorkitemAdapter(ABC):
    @abstractmethod
    async def get_issue(self, issue_id: int) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def list_issues(self, project_id: int, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    async def create_issue(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def update_issue(self, issue_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def add_note(self, issue_id: int, note: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def transition_issue(self, issue_id: int, status: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def get_project(self, project_id: int) -> Dict[str, Any]:
        pass
