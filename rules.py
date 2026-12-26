from datetime import date


def calculate_risk(market, top10_share, named_founders=None, hype_words=None):
    """Return score, band, reasons and unknown checks. None means unknown."""
    score = 0
    reasons = []
    unknown = []

    def check(label, flagged, points):
        nonlocal score
        if flagged is None:
            unknown.append(label)
        elif flagged:
            score += points
            reasons.append(f"{label} (+{points})")

    launch = market.get("launch_date")
    new = (date.today() - date.fromisoformat(launch)).days < 30 if launch else None
    check("Very new coin", new, 10)

    volume, cap = market.get("volume"), market.get("market_cap")
    low = volume < 0.01 * cap if volume is not None and cap else None
    check("Low trading", low, 20)

    big = top10_share > 50 if top10_share is not None else None
    check("Few big wallets", big, 25)

    hidden = not named_founders if named_founders is not None else None
    check("Hidden team", hidden, 15)

    no_site = not market.get("website") and not market.get("whitepaper")
    check("No website or whitepaper", no_site, 10)

    check("Hype words", hype_words, 20)

    score = min(score, 100)
    band = "LOW" if score <= 30 else "MEDIUM" if score <= 60 else "HIGH"
    return {"score": score, "band": band, "reasons": reasons, "unknown": unknown}


if __name__ == "__main__":
    # The example from the seminar slides: should give 70, HIGH
    sample = {
        "launch_date": date.fromordinal(date.today().toordinal() - 9).isoformat(),
        "volume": 1,
        "market_cap": 1000,
        "website": "example.com",
        "whitepaper": "example.com/paper",
    }
    print(calculate_risk(sample, 60, named_founders=False, hype_words=False))
