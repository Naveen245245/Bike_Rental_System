"""
ASGI config for RB project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/3.2/howto/deployment/asgi/
"""

import utils.session
import os

from django.core.asgi import get_asgi_application

import utils.transport
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'RB.settings')

application = get_asgi_application()
