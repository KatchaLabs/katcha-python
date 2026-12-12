from setuptools import setup, find_packages

VERSION = '0.1.2'
DESCRIPTION = 'Python package for Katcha'
LONG_DESCRIPTION = 'Validate and display captcha for Katcha'

# Setting up
setup(
  # the name must match the folder name 'verysimplemodule'
  name="katcha-python",
  version=VERSION,
  author="Katcha",

  description=DESCRIPTION,
  long_description=LONG_DESCRIPTION,
  packages=find_packages(),
  install_requires=["requests"],
  keywords=['captcha', 'api', 'katcha'],
)
