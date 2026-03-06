from typing import Dict, Any


def build_audit_event(action: str, provider: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "domain": "design-adapter-sdk",
        "action": action,
        "provider": provider,
        "payload": payload,
    }
