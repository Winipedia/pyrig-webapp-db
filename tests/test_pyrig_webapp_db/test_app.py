"""Test module."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from http import HTTPStatus

import pytest
import reflex as rx
import requests

from pyrig_webapp_db.app import index


def test_index() -> None:
    """Test method."""
    assert isinstance(index(), rx.Component)


@pytest.mark.filterwarnings("ignore::urllib3.exceptions.InsecureRequestWarning")
def test_web_app_site() -> None:
    """Test method."""
    ip = "130.61.78.155"
    http_url = f"http://{ip}"
    http_url_example = f"http://{ip}/example"
    https_url = f"https://{ip}"
    https_url_example = f"https://{ip}/example"

    total = 20
    num_http = int(total * 0.2)
    num_https = total - num_http
    urls = (
        [http_url] * num_http
        + [https_url] * num_https
        + [http_url_example] * num_http
        + [https_url_example] * num_https
    )
    with ThreadPoolExecutor() as executor:
        responses = [
            executor.submit(requests.get, url, timeout=60, verify=False) for url in urls
        ]
        for response in as_completed(responses):
            assert response.result().status_code == HTTPStatus.OK
