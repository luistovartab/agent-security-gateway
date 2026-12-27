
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

WORKSPACE = (BASE_DIR / "workspace").resolve()


def validate_arguments(arguments: dict) -> dict:
    if set(arguments) != {"path"}:
        return {
            "allowed": False,
            "reason": "INVALID_ARGUMENTS"
        }

    path = arguments["path"]

    if not isinstance(path, str) or not path.strip():
        return {
            "allowed": False,
            "reason": "INVALID_PATH"
        }

    if Path(path).is_absolute():
        return {
            "allowed": False,
            "reason": "PATH_NOT_ALLOWED"
        }

    try:
        target = (BASE_DIR / path).resolve()

        if not target.is_relative_to(WORKSPACE):
            return {
                "allowed": False,
                "reason": "PATH_NOT_ALLOWED"
            }

    except (OSError, ValueError, RuntimeError):
        return {
            "allowed": False,
            "reason": "INVALID_PATH"
        }

    return {
        "allowed": True,
        "reason": "PATH_POLICY_PASSED"
    }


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
    return validate_arguments(request["arguments"])
