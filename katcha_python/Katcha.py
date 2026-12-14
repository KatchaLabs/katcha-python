import json
import os
from html import escape
from urllib.parse import urlsplit
import requests

class Captcha:

    def __init__(self, site_key, secret_key):

        # Validate arguments
        if not site_key or not secret_key:
            raise ValueError("Arguments cannot be empty")

        # Assign arguments
        self.site_key = site_key
        self.secret_key = secret_key

    # Send HTTP request to verification API url and return the status
    def verify(self, response):
        # Validate argument
        if not response or (isinstance(response, str) and not response.strip()):
            raise ValueError("challenge_id cannot be empty.")

        # Validate argument type
        if not isinstance(response, str):
            raise ValueError("challenge_id must be string.")

        payload = {
          "site_key": self.site_key,
          "secret_key": self.secret_key,
          "challenge_id": response
        }

        # Send POST request to api
        try:
            url = os.environ.get("KATCHA_VERIFY_URL", "")
            endpoint = urlsplit(url)
            if endpoint.scheme != "https" or not endpoint.hostname or endpoint.username or endpoint.password:
                return False
            rsp = requests.post(url, json=payload, timeout=5, allow_redirects=False)
            return rsp.status_code == 200 and self.validate_response(rsp.content)
        except (ValueError, requests.RequestException):
            return False



    # JSON resposne body validator
    def validate_response(self, response):
        parsed = json.loads(response)
        return isinstance(parsed, dict) and parsed.get("success") is True


    def _widget(self, **options):
        attributes = {"site-key": self.site_key, **options}
        rendered = " ".join(
            f'data-{name}="{escape(str(value), quote=True)}"'
            for name, value in attributes.items()
            if value is not None
        )
        return f'<div class="katcha" {rendered}></div>'

    def displayWithColor(self, color=None):
        if color is None:
            raise ValueError("Captcha should have color")
        return self._widget(color=color)

    def displayWithLang(self, lang="fa"):
        return self._widget(lang=lang)

    def displayWithTheme(self, theme="light"):
        return self._widget(theme=theme)

    def displayWithCallBack(self, callback=None):
        if callback is None:
            raise ValueError("Captcha should have callback")
        return self._widget(callback=callback)

    def displayWithSize(self, size="normal"):
        return self._widget(size=size)

    def displayCaptcha(self, size="normal", callback=None, theme="light", color=None, lang="fa"):
        return self._widget(size=size, callback=callback, color=color, theme=theme, lang=lang)

    # Print API script tag
    def display_tag(self):
        return "<script src='https://widget.katcha.eu/1/api.js' async defer></script>"
