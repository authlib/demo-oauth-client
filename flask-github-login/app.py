from flask import Flask, url_for, session
from flask import render_template, redirect
from authlib.integrations.flask_client import OAuth


app = Flask(__name__)
app.secret_key = '!secret'
app.config.from_object('config')

mockatoo_url = app.config['MOCKATOO_URL']
GITHUB_URL = mockatoo_url + '/github' if mockatoo_url else 'https://github.com'
API_URL = GITHUB_URL + '/api/v3/' if mockatoo_url else 'https://api.github.com/'
oauth = OAuth(app)
oauth.register(
    name='github',
    authorize_url=GITHUB_URL + '/login/oauth/authorize',
    access_token_url=GITHUB_URL + '/login/oauth/access_token',
    api_base_url=API_URL,
    client_kwargs={
        'scope': 'read:user user:email'
    }
)


@app.route('/')
def homepage():
    user = session.get('user')
    return render_template('home.html', user=user)


@app.route('/login')
def login():
    redirect_uri = url_for('auth', _external=True)
    return oauth.github.authorize_redirect(redirect_uri)


@app.route('/auth')
def auth():
    token = oauth.github.authorize_access_token()
    user = oauth.github.get('user', token=token).json()
    if not user.get('email'):
        emails = oauth.github.get('user/emails', token=token).json()
        for email in emails:
            if email.get('primary') and email.get('verified'):
                user['email'] = email.get('email')
                break
    session['user'] = user
    return redirect('/')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')
