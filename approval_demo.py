import json
from pathlib import Path

from approval import authorize_request

request = json.loads(
    Path("examples/valid-request.json")
    .read_text(encoding="utf-8")
)

print(authorize_request(request))
