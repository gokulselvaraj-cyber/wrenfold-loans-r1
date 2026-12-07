"""Exports of the daily circulation figures."""


def export(exporter, fmt, rows):
    writer = getattr(exporter, f"to_{fmt}")
    return writer(rows)
