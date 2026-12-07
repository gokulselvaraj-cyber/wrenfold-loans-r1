"""Summer Reading Challenge: stickers and certificates."""

READING_CHALLENGE_STICKERS_FOR_CERTIFICATE = 6


def record_finished_book(card):
    card["stickers"] += 1
    card["certificate"] = card["stickers"] >= READING_CHALLENGE_STICKERS_FOR_CERTIFICATE
    return card
