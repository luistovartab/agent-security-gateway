
import json
from datetime import datetime, timezone
from pathlib import Path

from approval import authorize_request

LOG_FILE = Path(__file__).resolve().parent / "audit.jsonl"


def audited_authorize_request(request: dict) -> dict:
    result = authorize_request(request)

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "allowed": result["allowed"],
        "reason": result["reason"]
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")

    return result
