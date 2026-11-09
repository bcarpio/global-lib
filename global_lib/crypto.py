"""Org-wide crypto helpers exported by global-lib (a GLOBAL shared library)."""


def encrypt(data, key=None):
    """Return a (toy) encrypted form of data."""
    return f"enc({data})"


def decrypt(token, key=None):
    """Reverse of encrypt."""
    return token[4:-1] if token.startswith("enc(") else token
