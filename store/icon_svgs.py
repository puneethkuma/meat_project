"""Server-side mirror of the `ICONS` SVG library in
store/static/store/script.js.

The storefront's product cards render these icons entirely client-side
from a JS object, but the My Orders page is server-rendered (it needs
to work for historical orders whose product may since have been
deleted), so we keep a small Python copy here to draw the same
thumbnail glyph next to each order line item.
"""

ICON_SVGS = {
    "drumstick": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M40 8c-6 0-11 4-13 9-4-1-8 1-9 5-3 1-5 4-5 7 0 5 4 9 9 9h1c-1 3-1 6 1 8 2 3 6 4 9 3l2 9h5l-2-10c3-1 5-3 6-6 5-1 9-5 9-10 0-2-1-4-2-5 3-2 5-5 5-9 0-6-5-10-11-10zm-19 20a3 3 0 110-6 3 3 0 010 6z"/></svg>',
    "breast": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M32 8c11 0 20 8 20 20 0 10-7 18-16 20-1 3-4 5-4 5s-3-2-4-5c-9-2-16-10-16-20C12 16 21 8 32 8z"/></svg>',
    "wing": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M10 40c6-14 20-26 40-28-4 8-4 14 0 20-8 2-14 8-16 16-3-1-6-4-7-8-4 2-9 2-13 0-2-1-3-3-4 0z"/></svg>',
    "wholebird": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M22 10c8-4 16-2 20 4 6-2 12 1 13 6-4-1-6 1-6 4 4 2 6 6 4 10-2-3-5-4-8-3 1 4-1 8-5 10 0-3-2-5-4-6-3 6-10 9-17 7-8-2-13-9-12-17 1-6 6-11 15-15z"/></svg>',
    "mince": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M12 36c0-4 4-6 8-5 1-4 6-6 10-4 2-4 8-5 11-2 4-1 9 1 9 6 3 1 4 4 3 7-1 4-6 6-10 5-2 3-7 4-10 2-3 2-8 1-10-2-4 1-8-1-9-5-2-1-2-2-2-2z"/></svg>',
    "curry_chicken": '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="20" fill="none" stroke="currentColor" stroke-width="3"/><path fill="currentColor" d="M24 24l6 6-6 6 4 4 6-6 6 6 4-4-6-6 6-6-4-4-6 6-6-6z"/></svg>',
    "mutton_curry": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M14 20c0-6 5-11 12-11 5 0 9 3 11 7 2-4 6-7 11-7 7 0 12 5 12 11 0 5-3 9-7 10 1 2 1 5-1 7-2 3-6 4-9 3l-2 11h-6l-1-9c-3 1-6 0-8-2-2-2-3-5-2-8-4-1-8-5-8-10 0-1 0-1 0-2z"/></svg>',
    "chops": '<svg viewBox="0 0 64 64"><circle cx="24" cy="30" r="16" fill="none" stroke="currentColor" stroke-width="4"/><path fill="currentColor" d="M36 26l18-10 4 6-16 12z"/></svg>',
    "liver": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M14 26c4-10 16-16 28-12 8 3 14 11 12 20-2 9-12 15-22 13-9-2-16-9-18-17-1-2-1-3 0-4z"/></svg>',
    "mutton_mince": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M10 34c0-4 4-6 8-5 1-4 6-6 10-4 2-4 8-5 11-2 4-1 9 1 9 6 3 1 4 4 3 7-1 4-6 6-10 5-2 3-7 4-10 2-3 2-8 1-10-2-4 1-8-1-9-5-2-1-2-2-2-2z"/></svg>',
    "prawn": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M50 14c-10-4-22 0-27 10-3 6-2 13 2 18-4 1-8 4-9 8 5 1 10-1 13-4 4 4 10 6 16 4 9-3 15-12 13-21-1-6-4-11-8-15zM20 40c-2 2-3 5-2 8"/></svg>',
    "pomfret": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M6 32c8-10 20-16 32-14-3 5-3 9 0 14-3 5-3 9 0 14-12 2-24-4-32-14zm42-9l10-7-3 9 6 7-9-1-4 8-4-8-9 1 6-7-3-9z"/></svg>',
    "rohu": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M4 32c10-8 24-12 34-9-2 4-2 5 0 9-2 4-2 5 0 9-10 3-24-1-34-9zm38-6c6-4 12-6 16-4-2 2-2 3 0 4-4 2-10 4-16 4-2 0-2-2 0-4z"/></svg>',
    "fillet": '<svg viewBox="0 0 64 64"><rect x="10" y="20" width="44" height="24" rx="8" fill="none" stroke="currentColor" stroke-width="3"/><path d="M18 26q8 6 0 12M30 24q8 8 0 16M42 26q8 6 0 12" stroke="currentColor" stroke-width="2" fill="none"/></svg>',
    "crab": '<svg viewBox="0 0 64 64"><ellipse cx="32" cy="30" rx="18" ry="12" fill="currentColor"/><path fill="none" stroke="currentColor" stroke-width="3" d="M14 26L4 18M14 34L4 40M50 26l10-8M50 34l10 6M22 18l-4-8M42 18l4-8"/></svg>',
    "surmai": '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M4 34c10-10 26-16 38-12-3 5-3 9 0 12-3 5-3 9 0 12-12 4-28-2-38-12zm44-8l10-6-2 8 6 6-8 0-4 8-4-8-8 0 6-6z"/></svg>',
}

# Shown for order-history rows whose product has since been removed from
# the catalogue (or never had an icon), so the row still gets a glyph.
DEFAULT_ICON_SVG = (
    '<svg viewBox="0 0 64 64"><path fill="currentColor" '
    'd="M32 6c14 0 26 11 26 25S46 56 32 58C18 56 6 45 6 31S18 6 32 6zm0 8'
    'c-10 0-18 8-18 17s8 17 18 17 18-8 18-17-8-17-18-17zm-6 10h12v4H26z'
    'm0 8h12v4H26z"/></svg>'
)


def get_icon_svg(icon_key):
    return ICON_SVGS.get(icon_key, DEFAULT_ICON_SVG)
