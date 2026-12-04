"""Original line-art graphics for GlowGuide (inline SVG, pistachio green + dark pink)."""

PIST = "#A8C686"        # pistachio
PIST_DEEP = "#6E8F4E"   # deep pistachio
PIST_TINT = "#E6F0D8"
ROSE = "#B23A6A"        # dark pink
ROSE_DEEP = "#8F2A54"
ROSE_TINT = "#F7DCE6"


def sparkle(x, y, s, color, opacity=1):
    return (f'<path d="M{x} {y-s} Q{x} {y} {x+s} {y} Q{x} {y} {x} {y+s} '
            f'Q{x} {y} {x-s} {y} Q{x} {y} {x} {y-s}Z" fill="{color}" opacity="{opacity}"/>')


def leaf(x, y, angle, scale, color, vein="#FFFFFF"):
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({scale})">'
            f'<path d="M0 0C18 -26 56 -26 74 0C56 26 18 26 0 0Z" fill="{color}"/>'
            f'<path d="M4 0H66" stroke="{vein}" stroke-width="1.6" stroke-linecap="round" opacity=".7"/></g>')


def droplet(x, y, scale, color, opacity=1):
    return (f'<path transform="translate({x} {y}) scale({scale})" '
            f'd="M0 -15C6 -5 10 1 10 6A10 10 0 0 1 -10 6C-10 1 -6 -5 0 -15Z" '
            f'fill="{color}" opacity="{opacity}"/>')


HERO_ART = (
    '<svg class="hero-art" viewBox="0 0 320 270" role="img" aria-label="Serum bottle with leaves and sparkles">'
    f'<circle cx="170" cy="150" r="108" fill="{ROSE_TINT}" opacity=".75"/>'
    f'<circle cx="170" cy="150" r="80" fill="#FFFFFF" opacity=".55"/>'
    + leaf(60, 214, -38, 1.25, PIST_DEEP)
    + leaf(70, 222, -78, 1.0, PIST)
    + leaf(262, 214, -142, 1.15, PIST)
    + leaf(256, 226, -104, 0.9, PIST_DEEP)
    # serum bottle with dropper
    + f'<ellipse cx="166" cy="54" rx="15" ry="21" fill="{PIST_DEEP}"/>'
    + f'<rect x="153" y="70" width="26" height="10" rx="3" fill="{ROSE_DEEP}"/>'
    + f'<rect x="149" y="80" width="34" height="26" rx="6" fill="{PIST_DEEP}"/>'
    + f'<rect x="124" y="104" width="84" height="128" rx="22" fill="{ROSE}"/>'
    + '<rect x="134" y="116" width="10" height="96" rx="5" fill="#FFFFFF" opacity=".28"/>'
    + '<rect x="140" y="146" width="52" height="54" rx="10" fill="#FFF7FA"/>'
    + f'<path d="M150 182c8-14 24-14 32 0" stroke="{PIST_DEEP}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    + sparkle(166, 166, 7, ROSE)
    + droplet(98, 92, 1.1, ROSE, .85)
    + droplet(240, 120, 0.8, PIST_DEEP, .9)
    + droplet(226, 70, 0.6, ROSE, .6)
    + sparkle(86, 140, 11, PIST_DEEP)
    + sparkle(252, 58, 13, ROSE)
    + sparkle(280, 160, 7, PIST_DEEP, .8)
    + sparkle(112, 40, 6, ROSE, .7)
    + '</svg>'
)

DIVIDER = (
    '<div class="glow-divider"><svg viewBox="0 0 240 28" aria-hidden="true">'
    f'<path d="M0 14H92M148 14H240" stroke="{PIST}" stroke-width="1.5" stroke-linecap="round"/>'
    + leaf(118, 14, 200, 0.32, PIST_DEEP)
    + leaf(122, 14, -20, 0.32, PIST_DEEP)
    + sparkle(120, 14, 6, ROSE)
    + '</svg></div>'
)

ICONS = {
    "products": (
        '<svg viewBox="0 0 40 40" aria-hidden="true">'
        f'<circle cx="20" cy="20" r="19" fill="{PIST_TINT}"/>'
        f'<rect x="15" y="9" width="10" height="5" rx="2" fill="{PIST_DEEP}"/>'
        f'<rect x="12" y="13" width="16" height="19" rx="5" fill="{ROSE}"/>'
        '<rect x="15" y="19" width="10" height="7" rx="2" fill="#FFF7FA"/></svg>'),
    "features": (
        '<svg viewBox="0 0 40 40" aria-hidden="true">'
        f'<circle cx="20" cy="20" r="19" fill="{ROSE_TINT}"/>'
        + droplet(20, 22, 1.05, ROSE)
        + sparkle(28, 11, 4, PIST_DEEP) + '</svg>'),
    "groups": (
        '<svg viewBox="0 0 40 40" aria-hidden="true">'
        f'<circle cx="20" cy="20" r="19" fill="{PIST_TINT}"/>'
        f'<circle cx="15" cy="17" r="6" fill="{PIST_DEEP}"/>'
        f'<circle cx="26" cy="16" r="4.5" fill="{ROSE}"/>'
        f'<circle cx="21" cy="27" r="5" fill="{PIST}"/></svg>'),
}

PHOTO_PLACEHOLDER = (
    '<svg class="placeholder-art" viewBox="0 0 80 80" aria-hidden="true">'
    + leaf(14, 62, -40, 0.55, PIST)
    + leaf(66, 62, -140, 0.55, PIST_DEEP)
    + f'<rect x="28" y="22" width="24" height="40" rx="8" fill="{ROSE}" opacity=".85"/>'
    + f'<rect x="33" y="14" width="14" height="9" rx="3" fill="{PIST_DEEP}"/>'
    + sparkle(62, 20, 6, ROSE)
    + '</svg>'
)

NOTEBOOK_ART = (
    '<svg class="notebook-art" viewBox="0 0 300 200" role="img" aria-label="Ingredient leaves and droplets">'
    f'<rect x="20" y="16" width="260" height="168" rx="26" fill="{PIST_TINT}"/>'
    + leaf(70, 150, -60, 1.3, PIST_DEEP)
    + leaf(80, 156, -20, 1.0, PIST)
    + leaf(236, 150, -120, 1.2, PIST)
    + f'<circle cx="150" cy="92" r="44" fill="#FFFFFF"/>'
    + droplet(150, 96, 2.2, ROSE)
    + droplet(206, 58, 0.9, PIST_DEEP)
    + droplet(96, 62, 0.7, ROSE, .7)
    + sparkle(226, 104, 9, ROSE)
    + sparkle(64, 92, 7, PIST_DEEP)
    + '</svg>'
)
