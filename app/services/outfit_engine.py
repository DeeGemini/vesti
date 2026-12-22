import random
from datetime import date
from itertools import product

NEUTRALS = {"black", "white", "gray", "grey", "beige", "cream", "navy", "brown", "tan"}
NEVER_WORN_DAYS = 365


def colors_work(pieces):
    """True if the outfit has at most one non-neutral color."""
    pop_colors = {p.color.lower() for p in pieces if p.color.lower() not in NEUTRALS}
    return len(pop_colors) <= 1


def season_ok(item, season):
    """True if no season was requested, or the item fits it."""
    return season is None or item.season in ("all", season)

def days_since_worn(item, last_worn, today):
    """How many days since this item was worn. Never worn counts as a long time."""
    worn_on = last_worn.get(item.id)
    if worn_on is None:
        return NEVER_WORN_DAYS
    return (today - worn_on).days

def freshness_score(outfit, last_worn, today):
    """Average 'days since worn' across the outfit. Higher = more forgotten."""
    days = [days_since_worn(piece, last_worn, today) for piece in outfit]
    return sum(days) / len(days) if days else 0

def generate_outfits(items, season=None, limit=5, last_worn=None):
    last_worn = last_worn or {}
    today = date.today()
    usable = [item for item in items if season_ok(item, season)]

    by_category = {}
    for item in usable:
        by_category.setdefault(item.category, []).append(item)

    tops = by_category.get("top", [])
    bottoms = by_category.get("bottom", [])
    dresses = by_category.get("dress", [])
    shoes = by_category.get("shoes", [])
    outerwear = by_category.get("outerwear", []) + [None]  # None = no jacket

    bases = [(top, bottom) for top, bottom in product(tops, bottoms)]
    bases += [(dress,) for dress in dresses]

    outfits = []
    for base, shoe, outer in product(bases, shoes, outerwear):
        pieces = [*base, shoe]
        if outer is not None:
            pieces.append(outer)
        if colors_work(pieces):
            outfits.append(pieces)

    # Most forgotten outfits first, with a little randomness so results vary.
    outfits.sort(
        key=lambda o: freshness_score(o, last_worn, today) + random.uniform(0, 10), 
        reverse=True,
    )
    return outfits[:limit]