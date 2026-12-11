import os
import threading

import pytest
import requests
from werkzeug.serving import make_server

MOCKATOO_URL = os.getenv('MOCKATOO_URL')

pytestmark = pytest.mark.skipif(not MOCKATOO_URL, reason='Set MOCKATOO_URL to test against Mockatoo')

from app import app  # noqa: E402  app reads config at import; env is set before pytest runs


@pytest.fixture()
def server():
    httpd = make_server('127.0.0.1', 0, app, threaded=True)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f'http://127.0.0.1:{httpd.server_port}'
    httpd.shutdown()


def test_login_reaches_mockatoo(server):
    response = requests.get(server + '/login', allow_redirects=True)
    assert response.status_code == 200
    location = response.history[0].headers['Location']
    assert location.startswith(MOCKATOO_URL + '/github/login/oauth/authorize')
    assert 'name="email"' in response.text


def test_full_sign_in(server):
    email = os.getenv('MOCKATOO_TEST_EMAIL')
    password = os.getenv('MOCKATOO_TEST_PASSWORD')
    if not email or not password:
        pytest.skip('Set MOCKATOO_TEST_EMAIL and MOCKATOO_TEST_PASSWORD for the full sign-in test')

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(server + '/', timeout=30000)
        page.click('a[href="/login"]', timeout=30000)
        page.fill('input[name="email"]', email, timeout=30000)
        page.fill('input[name="password"]', password, timeout=30000)
        page.get_by_role('button', name='Log in with password').click(timeout=30000)
        page.get_by_role('button', name='Authorize', exact=True).click(timeout=30000)
        page.wait_for_url(server + '/', timeout=30000)
        assert email in page.content()
        browser.close()
