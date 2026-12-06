"""Late fees used by the southern branches."""


def compute_late_fee(days_late):
    return min(days_late * 25, 800)
