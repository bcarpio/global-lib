"""Org-wide observability helpers exported by global-lib."""


def emit(metric, value):
    """Emit a metric to the shared observability pipeline."""
    return {"metric": metric, "value": value}
