"""Ortam duman testi: paket ve temel bağımlılıklar yüklenebiliyor mu?"""

import sys


def test_python_version():
    assert sys.version_info[:2] == (3, 12)


def test_imports():
    import pandas  # noqa: F401
    import sklearn  # noqa: F401

    import uslup

    assert uslup.__version__
