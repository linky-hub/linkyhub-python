import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from linkyhub import ApiException, LinkyHub


class Server:
    """Answers each request with the next queued (status, headers, body)."""

    def __init__(self, replies):
        self.replies, self.requests = list(replies), []
        outer = self

        class H(BaseHTTPRequestHandler):
            def do_GET(self):
                outer.requests.append((self.path, dict(self.headers)))
                status, headers, body = outer.replies.pop(0)
                self.send_response(status)
                for k, v in headers.items():
                    self.send_header(k, v)
                data = json.dumps(body).encode()
                self.send_header("content-type", "application/json")
                self.send_header("content-length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *a):
                pass

        self.httpd = HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.httpd.server_port}/api/v3"


PAGE = {"data": [], "nextCursor": None}


def test_lists_products_with_bearer_and_base_url():
    s = Server([(200, {}, PAGE)])
    res = LinkyHub(api_key="ak_test", base_url=s.url).products.products_list(limit=5)
    assert res.data == [] and res.next_cursor is None
    path, headers = s.requests[0]
    assert path == "/api/v3/products?limit=5"
    assert headers["Authorization"] == "Bearer ak_test"
    assert headers["User-Agent"].startswith("linkyhub-python/")


def test_retries_429_and_5xx_honouring_retry_after():
    s = Server([(429, {"Retry-After": "0"}, {"error": "rate_limited"}), (503, {}, {}), (200, {}, PAGE)])
    LinkyHub(api_key="ak", base_url=s.url).products.products_list()
    assert len(s.requests) == 3


def test_gives_up_after_max_retries():
    s = Server([(500, {}, {"error": "server_error", "message": "x"})] * 2)
    with pytest.raises(ApiException) as e:
        LinkyHub(api_key="ak", base_url=s.url, max_retries=1).products.products_list()
    assert e.value.status == 500 and len(s.requests) == 2


def test_requires_key(monkeypatch):
    monkeypatch.delenv("LINKYHUB_API_KEY", raising=False)
    with pytest.raises(ValueError):
        LinkyHub()


def test_unknown_group():
    with pytest.raises(AttributeError):
        LinkyHub(api_key="ak").nope
