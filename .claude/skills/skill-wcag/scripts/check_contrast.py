#!/usr/bin/env python3
"""
check_contrast.py — WCAG 2.2-kleurcontrastchecker (zonder dependencies).

Waarom dit bestaat: kleurcontrast is de meest voorkomende toegankelijkheidsfout,
en juist hier is "het ziet er voor mij goed uit" onbetrouwbaar — de WCAG-ratio is
een precieze berekening, geen gevoelskwestie. Draai dit op elk foreground/
background-paar en elk UI-tokenpaar in plaats van te gokken.

Gebruik:
    python check_contrast.py <foreground> <background> [--kind text|ui] [--large]

    <foreground>, <background>  hexkleuren: #RGB, #RRGGBB, of zonder '#'.

Opties:
    --kind text   (default) tekst-/glyphcontrast — WCAG 1.4.3
    --kind ui     niet-tekstueel UI-contrast (borders, iconen, focusringen,
                  betekenisvolle graphics) — WCAG 1.4.11 (drempel 3:1, alleen AA)
    --large       behandel tekst als "groot" (>= 24px, of >= 18.66px vet).
                  Verlaagt de AA-drempel voor tekst van 4.5:1 naar 3:1.
                  Genegeerd bij --kind ui.
    --json        print een machineleesbaar resultaat in plaats van menselijk leesbare tekst.

Drempels (niveau AA, het overheidsdoel):
    normale tekst 4.5:1
    grote tekst   3.0:1
    UI / graphics 3.0:1
AAA-drempels voor tekst (7:1 / 4.5:1) worden alleen ter informatie getoond.

Exitcode: 0 als het paar AA HAALT voor de gevraagde context, 1 als het paar
FAALT (of 2 bij gebruiks-/parsefout) — zodat het in scripts en CI bruikbaar is.
"""

import argparse
import json
import sys


def parse_hex(value):
    """Parse '#RGB', '#RRGGBB' (of zonder '#') naar een (r, g, b)-tuple 0-255."""
    s = value.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(ch * 2 for ch in s)
    if len(s) != 6 or any(c not in "0123456789abcdefABCDEF" for c in s):
        raise ValueError(f"geen geldige hexkleur: {value!r}")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def _channel_luminance(c):
    """Lineariseer één 0-255-kanaal volgens de WCAG-formule voor relatieve luminantie."""
    cs = c / 255.0
    return cs / 12.92 if cs <= 0.03928 else ((cs + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb):
    r, g, b = (_channel_luminance(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(rgb1, rgb2):
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def evaluate(fg, bg, kind="text", large=False):
    ratio = contrast_ratio(parse_hex(fg), parse_hex(bg))
    if kind == "ui":
        aa_threshold, label = 3.0, "UI / niet-tekst"
        aaa_threshold = None
    elif large:
        aa_threshold, label = 3.0, "grote tekst"
        aaa_threshold = 4.5
    else:
        aa_threshold, label = 4.5, "normale tekst"
        aaa_threshold = 7.0
    return {
        "foreground": fg,
        "background": bg,
        "context": label,
        "ratio": round(ratio, 2),
        "aa_threshold": aa_threshold,
        "aa_pass": ratio >= aa_threshold,
        "aaa_threshold": aaa_threshold,
        "aaa_pass": (ratio >= aaa_threshold) if aaa_threshold else None,
    }


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Controleer een kleurenpaar tegen de WCAG 2.2 AA-contrastdrempels."
    )
    p.add_argument("foreground", help="foreground-hexkleur, bijv. #1B4DB3")
    p.add_argument("background", help="background-hexkleur, bijv. #FFFFFF")
    p.add_argument("--kind", choices=["text", "ui"], default="text",
                   help="tekstcontrast (1.4.3) of niet-tekstueel UI-contrast (1.4.11)")
    p.add_argument("--large", action="store_true",
                   help="behandel tekst als groot (>=24px of >=18.66px vet)")
    p.add_argument("--json", action="store_true", help="machineleesbare output")
    args = p.parse_args(argv)

    try:
        result = evaluate(args.foreground, args.background, args.kind, args.large)
    except ValueError as exc:
        print(f"fout: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result))
        return 0 if result["aa_pass"] else 1

    verdict = "PASS" if result["aa_pass"] else "FAIL"
    print(f"{result['foreground']} on {result['background']}  ({result['context']})")
    print(f"  contrastverhouding : {result['ratio']}:1")
    print(f"  WCAG AA vereist   : {result['aa_threshold']}:1  ->  {verdict}")
    if result["aaa_threshold"]:
        aaa = "pass" if result["aaa_pass"] else "fail"
        print(f"  (AAA vereist {result['aaa_threshold']}:1 -> {aaa}, alleen ter informatie)")
    if not result["aa_pass"]:
        print("  Oplossing: maak één kleur lichter/donkerder, of kies een toegankelijk token "
              "uit het palet van de organisatie. Toegankelijkheid gaat vóór merknauwkeurigheid.")
    return 0 if result["aa_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
