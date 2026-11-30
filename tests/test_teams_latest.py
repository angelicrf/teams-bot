import unittest
from unittest.mock import Mock, patch

from teams_latest import main, read_latest_post, send_test_message


class TeamsWebhookTests(unittest.TestCase):
    @patch("teams_latest.requests.post")
    def test_send_test_message_posts_expected_payload(self, post):
        response = Mock(status_code=200, text="ok")
        post.return_value = response

        result = send_test_message("https://example.com/webhook")

        self.assertIs(result, response)
        post.assert_called_once_with(
            "https://example.com/webhook",
            json={
                "contentType": "application/vnd.microsoft.card.adaptive",
                "content": {
                    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
                    "type": "AdaptiveCard",
                    "version": "1.4",
                    "body": [{"type": "TextBlock", "text": "success"}],
                },
            },
            timeout=30,
        )

    @patch("teams_latest.requests.get")
    def test_read_latest_post_uses_get_url_and_prints_sender_and_message(self, get):
        get.return_value = Mock(
            status_code=200,
            json=Mock(return_value={
                "from": {"user": {"displayName": "Alice"}},
                "body": {"content": "hello from teams"},
            }),
        )

        result = read_latest_post("https://example.com/latest")

        self.assertEqual(result["body"]["content"], "hello from teams")
        get.assert_called_once_with("https://example.com/latest", timeout=30)

    @patch("teams_latest.requests.post")
    def test_main_prefers_get_url_when_present(self, post):
        post.return_value = Mock(status_code=200, text="ok")

        with patch.dict("os.environ", {"TEAMS_GET_LAST_POSTS": "https://example.com/latest"}):
            with patch("teams_latest.requests.get") as get:
                get.return_value = Mock(
                    status_code=200,
                    json=Mock(return_value={
                        "from": {"user": {"displayName": "Alice"}},
                        "body": {"content": "hello"},
                    }),
                )
                self.assertEqual(main(), 0)

        with self.assertRaisesRegex(ValueError, "TEAMS_WEBHOOK_URL"):
            send_test_message("YOUR_WEBHOOK_URL_HERE")


if __name__ == "__main__":
    unittest.main()
