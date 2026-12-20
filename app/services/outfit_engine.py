import random
from itertools import product

NEUTRALS = {"black", "white", "gray", "grey", "beige", "cream", "navy", "brown", "tan"}


def colors_work(pieces):
    """True if the outfit has at most one non-neutral color."""
    pop_colors = {p.color.lower() for p in pieces if p.color.lower() not in NEUTRALS}
    return len(pop_colors) <= 1


def season_ok(item, season):
    """True if no season was requested, or the item fits it."""
    return season is None or item.season in ("all", season)


def generate_outfits(items, season=None, limit=5):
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

    random.shuffle(outfits)
    return outfits[:limit]