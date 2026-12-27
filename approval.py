from gateway import validate_request

APPROVAL_REQUIRED = frozenset({
    "read_file"
})


def authorize_request(request: dict) -> dict:
    result = validate_request(request)

    if not result["allowed"]:
        return result

    if request["tool"] in APPROVAL_REQUIRED:
        print("Human approval required:")
        print(f"Request ID: {request['request_id']}")
        print(f"Tool: {request['tool']}")
        print(f"Arguments: {request['arguments']!r}")

        approval = input("Approve? [y/N]: ")

        if approval.strip().lower() != "y":
            return {
                "allowed": False,
                "reason": "HUMAN_APPROVAL_DENIED"
            }

    return {
        "allowed": True,
        "reason": "AUTHORIZED"
    }
