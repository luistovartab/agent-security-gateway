
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

BASE_DIR = Path(__file__).resolve().parent

SCHEMA = json.loads(
    (BASE_DIR / "schemas/tool-request.schema.json")
    .read_text(encoding="utf-8")
)

ALLOWED_TOOLS = frozenset({
    "read_file",
    "list_files"
})

validator = Draft202012Validator(
    SCHEMA,
    format_checker=FormatChecker()
)


def validate_request(request: dict) -> dict:
    errors = list(validator.iter_errors(request))

    if errors:
        return {
            "allowed": False,
            "reason": "INVALID_REQUEST"
        }

    if request["tool"] not in ALLOWED_TOOLS:
        return {
            "allowed": False,
            "reason": "TOOL_NOT_ALLOWED"
        }

    return {
        "allowed": True,
        "reason": "TOOL_ALLOWLIST_PASSED"
    }
