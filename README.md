<h1>
  <img src="https://docs.katcha.eu/brand/favicon.svg" width="80" />
  Katcha
</h1>

Display the Katcha widget and verify challenge responses in Python.

## Installation
Install using pip:

```bash
python -m pip install katcha-python
```

To install from a source checkout, run this from the repository root:

```bash
python -m pip install .
```

## Usage
Set `KATCHA_VERIFY_URL` in your server environment to the HTTPS verification
URL supplied by your Katcha operator. See the [verification guide](https://docs.katcha.eu/api/verify).

```python
>>> from katcha_python import Katcha
>>> # Create a new instance of Captcha object
>>> captcha = Katcha.Captcha(site_key = "my_site_key", secret_key = "my_secret_key")
>>> # Verify challenge
>>> captcha.verify(response = "example_challenge_id")
True
>>> # Display API script tag
>>> captcha.display_tag()
"<script src='https://widget.katcha.eu/1/api.js' async defer></script>"
>>> # Display captcha HTML tag
>>> captcha.displayCaptcha()
'<div class="katcha" data-site-key="my_site_key" data-size="normal" data-theme="light" data-lang="fa"></div>'
```

---


### Functions

You can use the following functions with `captcha`:
| Function              | Parameters                                                      | Description                                      |
|-----------------------|-----------------------------------------------------------------|--------------------------------------------------|
| display_tag()         |                                                                 | Display Katcha javascript resource HTML code. |
| displayWithColor()    | color \| Required                                               | Display captcha HTML code with color             |
| displayWithLang()     | lang \| Optional(default: fa)                                   | Display captcha HTML code with language          |
| displayWithTheme()    | theme \| Optional(default: light)                               | Display captcha HTML code with theme             |
| displayWithCallBack() | callback \| Required                                            | Display captcha HTML code with callback          |
| displayWithSize()     | size \| Optional(default: normal)                               | Display captcha HTML code with size              |
| displayCaptcha()      | size, callback(default: None), theme, color(default: None),lang | Display captcha HTML code with all parameter.    |
