import os

# Set MOCKATOO_URL to sign in with a mock GitHub instead of a GitHub OAuth app,
# e.g. https://app.mockatoo.globalunderdog.com in development and tests.
MOCKATOO_URL = os.getenv('MOCKATOO_URL')

if MOCKATOO_URL:
    GITHUB_CLIENT_ID = 'mockatoo'
    GITHUB_CLIENT_SECRET = 'mockatoo-secret'
else:
    GITHUB_CLIENT_ID = os.getenv('GITHUB_CLIENT_ID')
    GITHUB_CLIENT_SECRET = os.getenv('GITHUB_CLIENT_SECRET')
