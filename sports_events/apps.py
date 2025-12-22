import sys
from urllib.parse import urlparse

from django.apps import AppConfig
from django.conf import settings


class SportsEventsConfig(AppConfig):
    name = "sports_events"

    def ready(self):
        if settings.USE_NGROK:
            # Only import pyngrok and install if we're actually going to use it
            from pyngrok import ngrok

            # Get the dev server port (defaults to 8000 for Django, can be overridden with the
            # last arg when calling `runserver`)
            addrport = urlparse(f"http://{sys.argv[-1]}")
            port = addrport.port if addrport.netloc and addrport.port else "8000"

            # Open a ngrok tunnel to the dev server
            public_url = ngrok.connect(port).public_url
            print(f'ngrok tunnel "{public_url}" -> "http://127.0.0.1:{port}"')
