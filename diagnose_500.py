import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portal_core.settings")
django.setup()

from django.test import Client

c = Client()
response = c.get('/')
print(f"Status Code: {response.status_code}")
if response.status_code == 500:
    print("RESPONSE CONTENT SLICE:")
    print(response.content.decode('utf-8', errors='ignore')[:5000]) # Print top parts containing traceback
