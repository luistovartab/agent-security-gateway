
import json
from pathlib import Path

from gateway import validate_request

base_dir = Path(__file__).resolve().parent

valid_request = json.loads(
    (base_dir / "examples/valid-request.json")
    .read_text(encoding="utf-8")
)

requests = {
    "Valid request": valid_request,

    "Unauthorized tool": {
        **valid_request,
        "tool": "execute_shell"
    },

    "Invalid UUID": {
        **valid_request,
        "request_id": "invalid"
    },

    "Missing arguments": {
        "request_id": valid_request["request_id"],
        "tool": "read_file"
    },

    "Self-authorized request": {
        **valid_request,
        "approved": True
    }
}

for name, request in requests.items():
    result = validate_request(request)
    print(f"{name}: {result}")
