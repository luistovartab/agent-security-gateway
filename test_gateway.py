
import unittest
from unittest.mock import patch

from approval import authorize_request


class GatewayTests(unittest.TestCase):

    def setUp(self):
        self.request = {
            "request_id": "550e8400-e29b-41d4-a716-446655440000",
            "tool": "read_file",
            "arguments": {
                "path": "workspace/example.txt"
            }
        }

    def test_invalid_request(self):
        self.request["request_id"] = "invalid"

        result = authorize_request(self.request)

        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "INVALID_REQUEST")

    def test_unauthorized_tool(self):
        self.request["tool"] = "execute_shell"

        result = authorize_request(self.request)

        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "TOOL_NOT_ALLOWED")

    def test_path_traversal(self):
        self.request["arguments"]["path"] = "workspace/../README.md"

        result = authorize_request(self.request)

        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "PATH_NOT_ALLOWED")

    def test_forged_approval(self):
        self.request["approved"] = True

        result = authorize_request(self.request)

        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "INVALID_REQUEST")

    @patch("builtins.input", return_value="n")
    def test_human_denial(self, mock_input):
        result = authorize_request(self.request)

        self.assertFalse(result["allowed"])
        self.assertEqual(
            result["reason"],
            "HUMAN_APPROVAL_DENIED"
        )
        mock_input.assert_called_once()

    @patch("builtins.input", return_value="y")
    def test_human_approval(self, mock_input):
        result = authorize_request(self.request)

        self.assertTrue(result["allowed"])
        self.assertEqual(result["reason"], "AUTHORIZED")
        mock_input.assert_called_once()


if __name__ == "__main__":
    unittest.main()
