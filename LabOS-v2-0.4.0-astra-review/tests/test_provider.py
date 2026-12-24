import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from labos.provider import ChatProvider


class TransportTests(unittest.TestCase):
    def test_real_http_transport(self):
        captured = []

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                captured.append((self.path, json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
                data = json.dumps({"usage": {"prompt_tokens":10,"completion_tokens":5}, "choices": [{"message": {"tool_calls": [{"id": "call-1", "function": {
                    "name": "retrieve_resources", "arguments": '{"query":"reference"}'}}]}}]}).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            provider = ChatProvider(f"http://127.0.0.1:{server.server_port}/v1", "test")
            action = provider.complete([{"role": "user", "content": "Analyze"}], [])
            self.assertEqual(action["arguments"], {"query": "reference"})
            self.assertEqual(captured[0][0], "/v1/chat/completions")
            self.assertEqual(provider.last_usage,{"prompt_tokens":10,"completion_tokens":5})
            controlled=ChatProvider(f"http://127.0.0.1:{server.server_port}/v1","test",max_tokens=100,temperature=0,think=False)
            controlled.complete([],[])
            self.assertEqual(captured[1][1]["max_tokens"],100)
            self.assertEqual(captured[1][1]["temperature"],0)
            self.assertIs(captured[1][1]["think"],False)
            self.assertNotIn("think",captured[0][1])
            self.assertIsNotNone(controlled.last_response)
            self.assertTrue(captured[0][1]["parallel_tool_calls"])
            self.assertEqual(captured[0][1]["tool_choice"], "required")
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
