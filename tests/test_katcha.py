import logging
import unittest
from unittest.mock import patch, Mock

from katcha_python import Katcha

class TestKatchaModule(unittest.TestCase):

  def setUp(self):
    # Changing log level to DEBUG
    loglevel = logging.DEBUG
    logging.basicConfig(level=loglevel)

    self.site_key = "test_site_key"
    self.secret_key = "test_secret_key"
    self.good_response = "{\"success\": true}"
    self.bad_response = "{\"status\": 404, \"message\": \"Challenge not exist\"}"
    self.captcha = Katcha.Captcha(site_key=self.site_key, secret_key=self.secret_key)
    self.test_site_key = "0000000000"
    self.test_secret_key = "00000000000000000000"
    self.test_response = "000000000000000000000000000000"
    self.test_captcha = Katcha.Captcha(site_key=self.test_site_key, secret_key=self.test_secret_key)

  def test_good_response(self):
    good_response = self.captcha.validate_response(self.good_response)
    self.assertTrue(good_response, "Expected True but got False")

  def test_bad_response(self):
    bad_response = self.captcha.validate_response(self.bad_response)
    self.assertFalse(bad_response, "Expected False but got True")

  def test_display_tag(self):
    script_tag = self.captcha.display_tag()
    self.assertTrue(len(script_tag) > 0)

  def test_display(self):
    captcha = self.captcha.displayCaptcha()
    self.assertTrue(len(captcha) > 0)

  def test_verify(self):
    with patch.dict("os.environ", {"KATCHA_VERIFY_URL": "https://verify.example/verify"}):
      with patch("katcha_python.Katcha.requests.post") as post:
        post.return_value = Mock(status_code=200, content=self.good_response)
        self.assertTrue(self.test_captcha.verify(self.test_response))
        post.assert_called_once_with(
          "https://verify.example/verify",
          json={"site_key": self.test_site_key, "secret_key": self.test_secret_key,
                "challenge_id": self.test_response},
          timeout=5, allow_redirects=False,
        )
        post.return_value.content = self.bad_response
        self.assertFalse(self.test_captcha.verify("invalid_response"))

if __name__ == '__main__':
    unittest.main()
