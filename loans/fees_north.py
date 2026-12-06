"""Late fees used by the northern branches."""


def compute_late_fee(days_late):
    return min(days_late * 20, 600)
