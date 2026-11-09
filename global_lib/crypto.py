"""Org-wide crypto helpers exported by global-lib (a GLOBAL shared library)."""


def encrypt(data, key=None, algorithm="aes256"):
    """Return a (toy) encrypted form of data using the named algorithm."""
    return f"{algorithm}:enc({data})"


def decrypt(token, key=None):
    """Reverse of encrypt."""
    return token[4:-1] if token.startswith("enc(") else token
