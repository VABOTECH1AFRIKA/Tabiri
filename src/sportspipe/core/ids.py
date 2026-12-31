import hashlib
import json
from typing import Any


def request_hash(source: str, endpoint: str, params: dict[str, Any]) -> str:
    payload = json.dumps(
        {"source": source, "endpoint": endpoint, "params": params},
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

