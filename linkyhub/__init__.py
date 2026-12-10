"""Official Linky Hub SDK for Python.

    from linkyhub import LinkyHub
    lh = LinkyHub(api_key="ak_...")
    page = lh.products.products_list(limit=50)

Every API group of the reference is an attribute (``lh.products``, ``lh.orders``,
``lh.print_on_demand`` ...) returning the generated ``linkyhub_api`` class for it.
"""
from __future__ import annotations

import importlib
import os

from urllib3.util.retry import Retry

import linkyhub_api
from linkyhub_api import ApiException

__all__ = ["LinkyHub", "ApiException", "DEFAULT_BASE_URL"]
__version__ = "0.1.0"

DEFAULT_BASE_URL = "https://linkyhub.net/api/v3"
RETRY_STATUSES = (429, 500, 502, 503, 504)


class LinkyHub:
    """Linky Hub API client.

    :param api_key: a personal API key (``ak_...``) or an OAuth access token.
        Defaults to the ``LINKYHUB_API_KEY`` environment variable.
    :param base_url: API base URL, for staging or a proxy.
    :param max_retries: retries on 429 and 5xx, honouring ``Retry-After``.
    """

    def __init__(self, api_key: str | None = None, *, base_url: str = DEFAULT_BASE_URL, max_retries: int = 3):
        api_key = api_key or os.environ.get("LINKYHUB_API_KEY")
        if not api_key:
            raise ValueError("Pass api_key= or set LINKYHUB_API_KEY")
        config = linkyhub_api.Configuration(host=base_url.rstrip("/"), access_token=api_key)
        config.retries = Retry(
            total=max_retries,
            connect=max_retries,
            read=0,  # a read timeout may mean the write landed: do not resend
            status_forcelist=RETRY_STATUSES,
            allowed_methods=None,  # writes too: 429/5xx answers mean the request was not applied
            backoff_factor=0.5,
            respect_retry_after_header=True,
            raise_on_status=False,
        )
        self.api_client = linkyhub_api.ApiClient(config)
        self.api_client.user_agent = f"linkyhub-python/{__version__}"

    def __getattr__(self, name: str):
        # lh.print_on_demand -> linkyhub_api.PrintOnDemandApi(api_client), cached
        cls_name = "".join(p.capitalize() for p in name.split("_")) + "Api"
        cls = getattr(linkyhub_api, cls_name, None)
        if name.startswith("_") or cls is None:
            raise AttributeError(name)
        api = cls(self.api_client)
        setattr(self, name, api)
        return api

    def close(self) -> None:
        self.api_client.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
