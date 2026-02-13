"""
WSGI configuration for PythonAnywhere deployment.

Copy this content to your WSGI configuration file on PythonAnywhere.
Replace 'yourusername' with your actual PythonAnywhere username.
"""

import os
import sys

# Add your project directory to the sys.path
path = '/home/yourusername/association_website'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variables
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

# Activate virtual environment
activate_this = '/home/yourusername/association_website/venv/bin/activate_this.py'
try:
    with open(activate_this) as file_:
        exec(file_.read(), dict(__file__=activate_this))
except FileNotFoundError:
    pass  # Virtual environment activation file not found

# Import Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
