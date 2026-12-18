import os

RECIPE = (
    "Black Opium-inspired kitchen perfume, 30.0g batch (~35ml, 15% "
    "concentrate). On a 0.1g scale, weigh into a clean glass bottle: "
    "vanilla absolute 1.2g, coffee absolute 1.0g, jasmine absolute 0.7g, "
    "orange blossom absolute 0.5g, pear accord oil 0.4g, "
    "patchouli oil 0.3g, cedarwood oil 0.2g, pink pepper oil 0.2g. "
    "Add perfumer's alcohol "
    "(190-proof/SDA 40B) 25.5g. Cap and swirl 1 minute until clear; "
    "warm in your hand if absolutes stay thick, never over flame. "
    "Label/date it. Macerate/cure 4 weeks in a cool dark cupboard, "
    "shaking daily in week 1, then weekly. Rest 3 days; if cloudy, "
    "filter through a coffee filter into a spray bottle. Opens pear "
    "and pink pepper, heart coffee, jasmine and orange blossom, "
    "dry-down vanilla, patchouli and cedar. Patch-test first: 1 spray "
    "inside the elbow, wait 24-48 hours; stop if redness/itching, "
    "avoid eyes, broken skin and flames, keep from children. Obey "
    "each supplier's IFRA skin limit: if lower, cut that material "
    "and top up with alcohol."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
