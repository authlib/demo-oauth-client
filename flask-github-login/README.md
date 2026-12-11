# GitHub login demo with Flask

You can learn Flask OAuth 2.0 client with this demo.

## Install

Install the required dependencies:

    $ pip install -U Flask Authlib requests

## Config

Create a GitHub OAuth App at <https://github.com/settings/developers>, make sure to add `http://127.0.0.1:5000/auth` into the callback URL.

Export the given client ID and secret as `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET`.

To try it without an OAuth app, set `MOCKATOO_URL=https://app.mockatoo.globalunderdog.com` instead, which signs in with [Mockatoo](https://mockatoo.globalunderdog.com)'s mock GitHub using a free test account. Leave `MOCKATOO_URL` unset in production.

## Run

Start server with:

    $ export FLASK_APP=app.py
    $ flask run

Then visit:

    http://127.0.0.1:5000/

## Test

Install the test dependencies:

    $ pip install -U pytest playwright
    $ python -m playwright install chromium

Then run the tests:

    $ pytest

The tests need `MOCKATOO_URL`. The full sign-in test also needs `MOCKATOO_TEST_EMAIL` and `MOCKATOO_TEST_PASSWORD`, and is skipped without them. CI runs both against Mockatoo's free local mock, `npx -y @mockatoo/mockatoo@0.4.0 local --port 4010` (email `test@example.com`, password `local`), so it needs no secrets.
