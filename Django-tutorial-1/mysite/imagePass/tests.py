from django.test import TestCase

# Create your tests here.

from cryptography.fernet import Fernet

# Generate once and store securely, for example as an env variable
key = Fernet.generate_key()
print(key)  # Copy this printed key and set in your config
'''
# In your settings or code
FERNET_KEY = b'your_copied_key_here'
f = Fernet(FERNET_KEY)
'''
