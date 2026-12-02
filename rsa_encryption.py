# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo>=0.26.0",
#     "plotly>=6.0",
# ]
# ///
#
# What is RSA encryption? Interactive slides that go with the video "RSA: the
# 49-year bet on factoring". The math follows Example 8.23 of Olympiad Number
# Theory (4th ed.). Cell names carry the numbers of the video's script blocks
# (B1 to B27).
#
# Three parts, matching the three questions of the opening:
#   1. What is RSA? The recipe on the toy key n = 33 (the 3 x 11 grid for phi,
#      Euclid backwards for d, lock 4 -> 31, unlock 31 -> 4), and why it works
#      (Euler's theorem).
#   2. Why does it all come down to factoring? factor -> phi -> d and back
#      (Vieta), Rabin's caveat, RSA-129, the records, the work estimate.
#   3. What does all of this mean? Careless keys (Fermat's method breaks a
#      617-digit key live), shared primes, quantum computers and the switch to
#      new standards, the bottom line.
#
# Cells marked OPTIONAL can be deleted for a shorter talk (rerun
# make_slides_layout.py afterwards). Cells marked CHECK hold news as of
# December 1, 2026.
#
# Present it as slides (arrow keys move; the charts have their own Play buttons):
#
#     uvx marimo run --sandbox rsa_encryption.py
#
# Or open it as a notebook (code hidden; "Show code" reveals it):
#
#     uvx marimo edit --sandbox rsa_encryption.py
#
# Everything the deck needs is inside this one file (so it also runs on molab):
# the slide text sizes (SLIDE_CSS, carried by the Part 1 divider) and the slide
# layout (the layout_file data URI below). After adding or removing cells, rerun
# make_slides_layout.py (cells named frag_* appear one step at a time).

import marimo

__generated_with = "0.26.0"
app = marimo.App(
    width="medium",
    app_title="RSA: the 49-year bet on factoring",
    layout_file=(
        "data:application/json;base64,"
        "eyJ0eXBlIjoic2xpZGVzIiwiZGF0YSI6eyJjZWxscyI6W3t9LHt9LHt9LHt9LHsi"
        "dHlwZSI6ImZyYWdtZW50In0se30seyJ0eXBlIjoiZnJhZ21lbnQifSx7fSx7InR5"
        "cGUiOiJmcmFnbWVudCJ9LHsidHlwZSI6ImZyYWdtZW50In0seyJ0eXBlIjoiZnJh"
        "Z21lbnQifSx7fSx7fSx7InR5cGUiOiJmcmFnbWVudCJ9LHt9LHsidHlwZSI6ImZy"
        "YWdtZW50In0se30seyJ0eXBlIjoiZnJhZ21lbnQifSx7fSx7InR5cGUiOiJmcmFn"
        "bWVudCJ9LHsidHlwZSI6ImZyYWdtZW50In0se30se30se30se30seyJ0eXBlIjoi"
        "ZnJhZ21lbnQifSx7fSx7InR5cGUiOiJmcmFnbWVudCJ9LHsidHlwZSI6ImZyYWdt"
        "ZW50In0se30seyJ0eXBlIjoiZnJhZ21lbnQifSx7InR5cGUiOiJmcmFnbWVudCJ9"
        "LHt9LHsidHlwZSI6ImZyYWdtZW50In0seyJ0eXBlIjoiZnJhZ21lbnQifSx7InR5"
        "cGUiOiJmcmFnbWVudCJ9LHt9LHt9LHt9LHt9LHsidHlwZSI6ImZyYWdtZW50In0s"
        "eyJ0eXBlIjoiZnJhZ21lbnQifSx7fSx7fSx7fSx7InR5cGUiOiJmcmFnbWVudCJ9"
        "LHsidHlwZSI6ImZyYWdtZW50In0se30se30seyJ0eXBlIjoiZnJhZ21lbnQifSx7"
        "fSx7InR5cGUiOiJmcmFnbWVudCJ9LHsidHlwZSI6ImZyYWdtZW50In0se30seyJ0"
        "eXBlIjoiZnJhZ21lbnQifSx7fSx7InR5cGUiOiJmcmFnbWVudCJ9LHsidHlwZSI6"
        "ImZyYWdtZW50In0seyJ0eXBlIjoiZnJhZ21lbnQifSx7fSx7InR5cGUiOiJmcmFn"
        "bWVudCJ9LHt9LHt9LHsidHlwZSI6ImZyYWdtZW50In0se30se30seyJ0eXBlIjoi"
        "ZnJhZ21lbnQifSx7InR5cGUiOiJmcmFnbWVudCJ9LHsidHlwZSI6ImZyYWdtZW50"
        "In0se30seyJ0eXBlIjoiZnJhZ21lbnQifSx7InR5cGUiOiJmcmFnbWVudCJ9LHt9"
        "LHt9LHt9LHsidHlwZSI6ImZyYWdtZW50In0seyJ0eXBlIjoiZnJhZ21lbnQifSx7"
        "fSx7InR5cGUiOiJmcmFnbWVudCJ9LHsidHlwZSI6ImZyYWdtZW50In0se30seyJ0"
        "eXBlIjoiZnJhZ21lbnQifSx7fSx7InR5cGUiOiJmcmFnbWVudCJ9LHt9LHsidHlw"
        "ZSI6ImZyYWdtZW50In0seyJ0eXBlIjoiZnJhZ21lbnQifSx7InR5cGUiOiJmcmFn"
        "bWVudCJ9LHsidHlwZSI6ImZyYWdtZW50In0se30se31dLCJkZWNrIjp7InRyYW5z"
        "aXRpb24iOiJzbGlkZSIsInZlcnRpY2FsQWxpZ24iOiJ0b3AifX19"
    ),
)


@app.cell(hide_code=True)
async def _():
    import sys

    if "pyodide" in sys.modules:  # running in the browser (WebAssembly): fetch plotly
        # __import__, not `import micropip`: marimo 0.26's `marimo run` leaves a dead
        # micropip import hook behind when a viewer's session ends, and any later
        # session whose cells *mention* micropip crashes on startup (no interactives).
        micropip = __import__("micropip")
        await micropip.install("plotly")

    import functools
    import math
    import random
    import time

    import marimo as mo
    import plotly.graph_objects as go
    return functools, go, math, mo, random, time


@app.cell(hide_code=True)
def _(functools, math, random):
    # The number theory behind the slides. Every number on screen comes from here.

    SMALL_PRIMES = [k for k in range(3, 2000, 2)
                    if all(k % j for j in range(3, math.isqrt(k) + 1, 2))]


    def is_probable_prime(n, rounds=16):
        """Trial division by small primes, then the Miller-Rabin test (one of the
        'stronger tests' real software uses). Deterministic: seeded by n."""
        if n < 2:
            return False
        for p in [2] + SMALL_PRIMES:
            if n % p == 0:
                return n == p
        d, s = n - 1, 0
        while d % 2 == 0:
            d, s = d // 2, s + 1
        rng = random.Random(n)
        for _ in range(rounds):
            x = pow(rng.randrange(2, n - 1), d, n)
            if x in (1, n - 1):
                continue
            for _ in range(s - 1):
                x = x * x % n
                if x == n - 1:
                    break
            else:
                return False
        return True


    def next_prime(n):
        """The first prime >= n."""
        if n <= 2:
            return 2
        n |= 1
        while not is_probable_prime(n):
            n += 2
        return n


    @functools.cache
    def careless_key(seed, bits=1024):
        """Two primes of about 309 digits, made the careless way: q is the first prime
        after p plus a 'small' random step of about 488 bits, so p and q agree in
        roughly their first 160 digits. (Hanno Bock's printers: the second prime was
        chosen close to the first.)"""
        rng = random.Random(seed)
        p = next_prime(rng.getrandbits(bits) | (1 << (bits - 1)))
        q = next_prime(p + rng.getrandbits(bits // 2 - 24))
        return p, q


    def fermat(n, max_steps=1000):
        """Fermat's method: try x = ceil(sqrt n), x + 1, ... until x^2 - n is a perfect
        square y^2; then n = (x - y)(x + y). Returns the tries (x, x^2 - n, y or None)
        and the two factors, or None if it gave up."""
        x = math.isqrt(n)
        if x * x < n:
            x += 1
        tries = []
        for _ in range(max_steps):
            gap = x * x - n
            y = math.isqrt(gap)
            square = y * y == gap
            tries.append((x, gap, y if square else None))
            if square:
                return tries, (x - y, x + y)
            x += 1
        return tries, None


    RECORD_DIGITS = 270
    SIEVE_C = (64 / 9) ** (1 / 3)  # 1.923...


    def sieve_work(digits):
        """The number field sieve's usual running-time formula for a number with this
        many digits, exp(1.923 (ln n)^(1/3) (ln ln n)^(2/3)), with its small correction
        term dropped. A rough estimate: only ratios between sizes mean anything."""
        ln_n = digits * math.log(10)
        return math.exp(SIEVE_C * ln_n ** (1 / 3) * math.log(ln_n) ** (2 / 3))


    def vs_record(digits):
        """Rough work for this many digits, divided by the work for the 270-digit record."""
        return sieve_work(digits) / sieve_work(RECORD_DIGITS)


    def in_words(x):
        """A big ratio in words: 31, 4,700, 3.5 million, 35 billion, 10^15, ..."""
        if x < 1:
            return "1/" + in_words(1 / x)
        if x < 10:
            return f"{x:.1f}"
        if x < 1e6:
            return f"{x:,.0f}"
        for size, word in ((1e6, "million"), (1e9, "billion"), (1e12, "trillion")):
            if x < size * 1000:
                return f"{x / size:.1f} {word}" if x < 10 * size else f"{x / size:.0f} {word}"
        return f"10^{math.floor(math.log10(x))}"


    def repeat_length(m, n):
        """Smallest t >= 1 with m^(1 + t) = m (mod n): how often the powers of m repeat."""
        t, x = 1, m * m % n
        while x != m % n:
            x, t = x * m % n, t + 1
        return t
    return (
        RECORD_DIGITS,
        careless_key,
        fermat,
        in_words,
        is_probable_prime,
        repeat_length,
        vs_record,
    )


@app.cell(hide_code=True)
def _(mo):
    # Chart styling (light or dark, following marimo's theme) and the Play buttons.

    _dark = mo.app_meta().theme == "dark"
    C = {
        "surface": "#1a1a19" if _dark else "#fcfcfb",
        "ink": "#f0efec" if _dark else "#0b0b0b",
        "ink2": "#c3c2b7" if _dark else "#52514e",
        "muted": "#898781",
        "faint": "#3a3a37" if _dark else "#d6d5cd",
        "grid": "#2c2c2a" if _dark else "#e1e0d9",
        "axis": "#383835" if _dark else "#c3c2b7",
        "blue": "#3987e5" if _dark else "#2a78d6",
        "orange": "#d95926" if _dark else "#eb6834",
        "aqua": "#199e70" if _dark else "#1baf7a",
    }
    FONT = 'system-ui, -apple-system, "Segoe UI", sans-serif'

    # Slide text sizes, as a <style> tag that rides along on the Part 1 divider, so this
    # one file carries them wherever it goes (molab fetches nothing but the .py).
    # Only the slides view is affected (.mo-slide-content); the notebook view keeps
    # marimo's defaults. Body text is 28px instead of marimo's 24px; the slide theme
    # pins paragraphs and list items, hence !important. Headings and KaTeX math are
    # sized in em, so they scale along. [data-size] marks the deck's own HTML layouts
    # (bands, flows, notes, big numbers): markdown inside them takes the wrapper's size.
    SLIDE_CSS = "<style>" + " ".join([
        ".mo-slide-content .markdown.prose { font-size: 1.75rem !important; line-height: 1.5; }",
        ".mo-slide-content .markdown.prose .paragraph,",
        ".mo-slide-content .markdown.prose li { font-size: inherit !important; }",
        ".mo-slide-content [data-size] .markdown.prose { font-size: inherit !important;"
        " line-height: inherit; }",
        ".mo-slide-content .markdown.prose h1 { font-size: 2em !important; margin-bottom: 0.35em; }",
        ".mo-slide-content .markdown.prose h2 { font-size: 1.35em !important;"
        " margin-bottom: 0.45em; }",
        ".mo-slide-content .markdown.prose small { font-size: 0.72em; }",
    ]) + "</style>"


    def style(fig, height=460, legend="top", top=60, bottom=45):
        """Common look. ``top`` and ``bottom`` are margins in pixels: room for the
        caption (the figure title) and legend above, and for the player below."""
        legends = {
            "top": dict(orientation="h", x=0, y=1.0, xanchor="left", yanchor="bottom"),
            "right": dict(orientation="v", x=1.02, y=1, xanchor="left", yanchor="top"),
            "none": dict(),
        }
        fig.update_layout(
            height=height,
            margin=dict(l=60, r=30, t=top, b=bottom),
            paper_bgcolor=C["surface"],
            plot_bgcolor=C["surface"],
            font=dict(family=FONT, size=16, color=C["ink2"]),
            title=dict(font=dict(size=18, color=C["ink"]), x=0.01, xanchor="left",
                       y=1, yanchor="top", pad=dict(t=12)),
            legend=legends[legend] | dict(font=dict(color=C["ink2"])),
            showlegend=legend != "none",
            hoverlabel=dict(font=dict(family=FONT)),
        )
        fig.update_xaxes(gridcolor=C["grid"], zerolinecolor=C["axis"], linecolor=C["axis"],
                         tickfont=dict(color=C["muted"]))
        fig.update_yaxes(gridcolor=C["grid"], zerolinecolor=C["axis"], linecolor=C["axis"],
                         tickfont=dict(color=C["muted"]))
        fig.update_annotations(font=dict(color=C["ink2"], size=14))
        return fig


    def add_player(fig, duration):
        """Play / Pause / Start over buttons in the bottom margin. Call after style()."""
        plot_px = fig.layout.height - fig.layout.margin.t - fig.layout.margin.b

        def _run(from_current):
            return dict(frame=dict(duration=duration, redraw=True), transition=dict(duration=0),
                        fromcurrent=from_current, mode="immediate")

        buttons = [dict(label="▶ Play", method="animate", args=[None, _run(True)]),
                   dict(label="❚❚ Pause", method="animate",
                        args=[[None], dict(frame=dict(duration=0, redraw=False),
                                           transition=dict(duration=0), mode="immediate")]),
                   dict(label="↺ Start over", method="animate", args=[None, _run(False)])]
        fig.update_layout(updatemenus=[dict(
            type="buttons", direction="left", showactive=False, x=0, y=-34 / plot_px,
            xanchor="left", yanchor="top", pad=dict(t=0, r=10), bgcolor=C["surface"],
            bordercolor=C["axis"], font=dict(color=C["ink"], size=13), buttons=buttons)])
        return fig


    def digits_box(digits, lit=0, size="0.8rem"):
        """A long number in a monospace block; the first ``lit`` digits in orange."""
        head, tail = digits[:lit], digits[lit:]
        return mo.Html(
            f"<div style='font-family: ui-monospace, Consolas, monospace; font-size: {size};"
            f" line-height: 1.35; overflow-wrap: anywhere; word-break: break-all'>"
            f"<span style='color: {C['orange']}; font-weight: 600'>{head}</span>{tail}</div>")


    def note(text, color=None, size="1.6rem"):
        """Markdown beside a coloured bar, at full slide size (marimo's callouts and
        blockquotes shrink their text)."""
        return mo.Html(
            f"<div data-size style='border-left: 5px solid {color or C['muted']}; padding: "
            f"0.3rem 0 0.3rem 1.1rem; margin: 0.7rem 0; font-size: {size}'>"
            f"{mo.md(text).text}</div>")


    def big(text, size="1.75rem", center=False):
        """Markdown at a chosen size (SLIDE_CSS lets it inherit the wrapper's)."""
        align = "text-align: center; " if center else ""
        return mo.Html(f"<div data-size style='{align}font-size: {size}'>{mo.md(text).text}</div>")


    def band(mark, title, sub, color, dim=False):
        """A full-width coloured band: a big mark, a title, and a line underneath."""
        return mo.Html(
            f"<div style='display: flex; align-items: center; gap: 1.8rem; padding: 1.15rem 1.6rem;"
            f" margin: 1rem 0; border-left: 8px solid {color}; background: {color}14;"
            f" border-radius: 8px; opacity: {0.3 if dim else 1}'>"
            f"<div style='font-size: 4rem; font-weight: 800; color: {color}; min-width: 3.2rem;"
            f" text-align: center; line-height: 1'>{mark}</div>"
            f"<div><div style='font-size: 2.15rem; font-weight: 650; line-height: 1.25;"
            f" color: {C['ink']}'>{title}</div>"
            f"<div style='font-size: 1.45rem; color: {C['ink2']}; margin-top: 0.35rem'>{sub}</div>"
            f"</div></div>")


    PARTS = [
        ("1", "What is RSA?",
         "The recipe, on a key small enough to do by hand, and why it works.", C["blue"]),
        ("2", "Why does it all come down to factoring?",
         "From the public key back to the secret, and how hard that is.", C["aqua"]),
        ("3", "What does all of this mean for the encryption we rely on?",
         "Careless keys, quantum computers, and what comes next.", C["orange"]),
    ]


    def part_band(k, dim=False):
        mark, title, sub, color = PARTS[k - 1]
        return band(mark, title, sub, color, dim)


    def part_map(current):
        """A part divider: all three parts, the current one lit."""
        return mo.Html(mo.md(f"# Part {current} of 3").text
                       + "".join(part_band(k, dim=k != current).text for k in (1, 2, 3)))


    def flow(steps, joiners=None):
        """Boxes joined by symbols (arrows unless ``joiners`` says otherwise); steps are
        (label, markdown, color)."""
        parts = []
        for i, (label, body, color) in enumerate(steps):
            if i:
                symbol = joiners[i - 1] if joiners else "→"
                parts.append(f"<div style='font-size: 3.2rem; color: {C['muted']}'>{symbol}</div>")
            parts.append(
                f"<div data-size style='flex: 1; border: 2px solid {color}; border-radius: 12px;"
                f" padding: 1.2rem 1.2rem; text-align: center; background: {color}10;"
                f" font-size: 2.3rem'><div style='font-size: 1.3rem; color: {C['ink2']};"
                f" margin-bottom: 0.5rem'>{label}</div>{mo.md(body).text}</div>")
        return mo.Html("<div style='display: flex; align-items: center; gap: 1rem; "
                       "margin: 1.6rem 0'>" + "".join(parts) + "</div>")


    def cards(items, center=False):
        """Big-number cards side by side; items are (value, label, caption). Plain HTML,
        so a fragment made of them appears in order (marimo's stat widgets render late)."""
        boxes = "".join(
            f"<div style='border: 1px solid {C['axis']}; border-radius: 12px; "
            f"padding: 0.9rem 1.8rem; min-width: 14rem'>"
            f"<div style='font-size: 1.3rem; color: {C['ink2']}'>{label}</div>"
            f"<div style='font-size: 3.4rem; font-weight: 700; line-height: 1.15;"
            f" color: {C['ink']}'>{value}</div>"
            f"<div style='font-size: 1.25rem; color: {C['muted']}'>{caption}</div></div>"
            for value, label, caption in items)
        justify = "center" if center else "flex-start"
        return mo.Html(f"<div style='display: flex; gap: 1.4rem; flex-wrap: wrap; "
                       f"justify-content: {justify}; margin: 0.8rem 0'>{boxes}</div>")
    return (C, SLIDE_CSS, add_player, band, big, cards, digits_box, flow, note, part_band,
            part_map, style)


@app.cell(hide_code=True)
def b01_rumour(mo):
    # OPTIONAL (B1) and CHECK: news from 2026-11-28 to 30. Cut together with B25.
    # Plain mo.md on purpose: the first slide must render before reveal.js builds the
    # deck, or the deck opens further in (mo.Html outputs arrive later). That's also
    # why SLIDE_CSS rides on the Part 1 divider: a <style> tag on this slide, even
    # inside plain mo.md, delays it and the deck opens on slide 2.
    mo.md(r"""
    ## November 28 to 30, 2026

    <div style="margin: 2.2rem 0 1.6rem; padding: 1.8rem 2rem; border-radius: 14px; background: rgba(137, 135, 129, 0.14); text-align: center"><div style="font-size: 1.5rem; opacity: 0.75">a rumour goes viral online</div><div style="font-size: 3.2rem; font-style: italic; font-weight: 650; margin-top: 0.6rem">"An AI lab broke 2048-bit RSA."</div></div>

    RSA has been protecting secrets since the 1970s.
    """)
    return


@app.cell(hide_code=True)
def frag_b01_stamp(note):
    note(r"**No factors published** (as of December 1, 2026).", size="2rem")
    return


@app.cell(hide_code=True)
def b02_title(mo):
    # Plain mo.md on purpose (see b01_rumour).
    mo.md(r"""
    <div style="text-align: center; margin-top: 1.6rem"><div style="font-size: 5.5rem; line-height: 1.1">🔒</div><h1>RSA: the 49-year bet on factoring</h1><div style="font-size: 2.1rem">RSA is safe <b>as long as factoring huge numbers is hard.</b></div></div>
    """)
    return


@app.cell(hide_code=True)
def frag_b02_stats(cards, mo):
    mo.Html(
        "<div style='text-align: center; margin-top: 2rem'>"
        + mo.md(r"**September 2026:** the factoring record fell twice, both times with AI "
                r"helping write the code.").text
        + cards([("270 digits", "the factoring record", "September 2026"),
                 ("617 digits", "a standard RSA key", "2048 bits")], center=True).text
        + "</div>")
    return


@app.cell(hide_code=True)
def b02_questions(mo):
    mo.md(r"""
    ## Three questions
    """)
    return


@app.cell(hide_code=True)
def frag_b02_q1(part_band):
    part_band(1)
    return


@app.cell(hide_code=True)
def frag_b02_q2(part_band):
    part_band(2)
    return


@app.cell(hide_code=True)
def frag_b02_q3(part_band):
    part_band(3)
    return


@app.cell(hide_code=True)
def part1(SLIDE_CSS, mo, part_map):
    # Also carries the slide text sizes (SLIDE_CSS) for the whole deck. A slide with no
    # fragments, always in the deck, and not the first (see b01_rumour).
    mo.Html(SLIDE_CSS + part_map(1).text)
    return


@app.cell(hide_code=True)
def b03_lock(mo):
    mo.md(r"""
    ## A lock anyone can close

    You want strangers to send you secrets, but you've **never met** to agree on a
    password.
    """)
    return


@app.cell(hide_code=True)
def frag_b03_keys(C, mo):
    def _panel(icon, title, body, color):
        return (f"<div style='flex: 1; min-width: 14rem; border-left: 6px solid {color}; "
                f"padding: 0.6rem 1.2rem; background: {color}10; border-radius: 8px'>"
                f"<div style='font-size: 4.6rem'>{icon}</div>"
                f"<div style='font-size: 1.75rem; line-height: 1.45'><b>{title}</b> {body}</div>"
                f"</div>")

    mo.Html(
        mo.md(r"**1976, Diffie and Hellman:** a *public key*.").text
        + "<div style='display: flex; gap: 2rem; flex-wrap: wrap; margin-top: 0.6rem'>"
        + _panel("🔓", "Public key:", "an open padlock. Hand it to everyone: anyone can snap "
                 "it shut on a message.", C["blue"])
        + _panel("🔑", "Private key:", "only you have it, and only it opens the lock.",
                 C["aqua"])
        + "</div>")
    return


@app.cell(hide_code=True)
def b04_rsa(C, mo):
    def _person(first, initial, rest):
        return (f"<div style='flex: 1; text-align: center'><div style='font-size: 8rem;"
                f" font-weight: 800; color: {C['orange']}; line-height: 1'>{initial}</div>"
                f"<div style='font-size: 2.1rem; margin-top: 0.6rem'>{first} "
                f"<b>{initial}</b>{rest}</div></div>")

    mo.Html(
        mo.md(r"""
    ## 1977: the padlock, built from number theory

    Three researchers at MIT:
    """).text
        + "<div style='display: flex; gap: 2rem; margin: 2.2rem 0 1.4rem'>"
        + _person("Ron", "R", "ivest") + _person("Adi", "S", "hamir")
        + _person("Leonard", "A", "dleman") + "</div>")
    return


@app.cell(hide_code=True)
def frag_b04_cocks(note):
    note(r"Clifford Cocks, a British mathematician at GCHQ, found the same idea in **1973**. "
         r"It stayed classified until **1997**.", size="1.6rem")
    return


@app.cell(hide_code=True)
def b05_primes(C, flow, mo):
    mo.Html(
        mo.md(r"## The recipe, step 1: two secret primes").text
        + flow([("secret prime", r"$p$", C["orange"]), ("secret prime", r"$q$", C["orange"]),
                ("public", r"$n = pq$", C["blue"])], joiners=["×", "→"]).text)
    return


@app.cell(hide_code=True)
def frag_b05_toy(C, flow, mo):
    mo.Html(
        mo.md(r"**A toy key:**").text
        + flow([("p", r"$3$", C["orange"]), ("q", r"$11$", C["orange"]),
                ("n", r"$33$", C["blue"])], joiners=["×", "="]).text)
    return


@app.cell(hide_code=True)
def b05b_real_primes(mo):
    # OPTIONAL (B5b). Book: Theorem 8.5, Table 8.1, Section 8.2, Example 8.10.
    mo.md(r"""
    ## Where do real primes come from?

    Real keys use two primes of about **309 digits** each.

    About **1 in 710** numbers that size is prime (the prime number theorem), so:
    pick random candidates and test them.
    """)
    return


@app.cell(hide_code=True)
def frag_b05b_fermat(mo):
    mo.md(r"""
    **Fermat's little theorem** gives a quick test. If $n$ is prime, then for every $a$ sharing no factor with $n$,

    $$a^{n-1} \equiv 1 \pmod n.$$
    """)
    return


@app.cell(hide_code=True)
def frag_b05b_trap(mo):
    mo.md(r"""
    **The trap:** $561 = 3 \times 11 \times 17$ passes for *every* base that shares no
    factor with it. So real software uses stronger tests (such as Miller-Rabin).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    fermat_n = mo.ui.dropdown(
        {"563 (a prime)": 563, "341 = 11 × 31": 341, "91 = 7 × 13": 91,
         "561 = 3 × 11 × 17": 561},
        value="561 = 3 × 11 × 17", label="test the number")
    return (fermat_n,)


@app.cell(hide_code=True)
def b05b_fermat_test(C, fermat_n, go, math, mo, style):
    # OPTIONAL (B5b), interactive: Fermat's test on every base at once.
    def _fermat_strip(n, per_row=40):
        """Every base a = 1, ..., n - 1 as a cell: passes, fails, or shares a factor."""
        rows = -(-(n - 1) // per_row)
        z, hover = [], []
        for r in range(rows):
            z_row, hover_row = [], []
            for c in range(per_row):
                a = r * per_row + c + 1
                if a >= n:
                    z_row.append(None)
                    hover_row.append("")
                    continue
                if math.gcd(a, n) > 1:
                    z_row.append(0)
                    hover_row.append(f"a = {a} shares the factor {math.gcd(a, n)} with {n}")
                else:
                    value = pow(a, n - 1, n)
                    z_row.append(2 if value == 1 else 1)
                    hover_row.append(f"a = {a}: a^{n - 1} ≡ {value} (mod {n})")
            z.append(z_row)
            hover.append(hover_row)
        return z, hover

    _n = fermat_n.value
    _z, _hover = _fermat_strip(_n)
    _flat = [v for row in _z for v in row if v is not None]
    _coprime = sum(1 for v in _flat if v > 0)
    _passed = sum(1 for v in _flat if v == 2)
    _fig = go.Figure(go.Heatmap(
        z=_z, customdata=_hover, hovertemplate="%{customdata}<extra></extra>", zmin=0, zmax=2,
        colorscale=[[0, C["faint"]], [0.33, C["faint"]], [0.33, C["orange"]],
                    [0.67, C["orange"]], [0.67, C["aqua"]], [1, C["aqua"]]],
        showscale=False, xgap=2, ygap=2))
    _fig.update_xaxes(visible=False)
    _fig.update_yaxes(visible=False, autorange="reversed", scaleanchor="x", constrain="domain")
    _fig.update_layout(title_text=(f"{_n}: {_passed} of the {_coprime} bases sharing no factor "
                                   f"with {_n} pass"))
    style(_fig, height=150 + 21 * len(_z), legend="none", top=50, bottom=20)

    mo.vstack([
        mo.md(r"## Fermat's test, every base at once"),
        mo.hstack([fermat_n, mo.md(
            "<span style='color: #1baf7a'>■</span> passes &nbsp; "
            "<span style='color: #eb6834'>■</span> fails &nbsp; "
            "<span style='color: #898781'>■</span> shares a factor")], justify="start", gap=2),
        _fig,
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    grid_pq = mo.ui.dropdown({"3 × 11 = 33": (3, 11), "5 × 7 = 35": (5, 7),
                              "3 × 5 = 15": (3, 5), "7 × 11 = 77": (7, 11)},
                             value="3 × 11 = 33", label="$n$")
    return (grid_pq,)


@app.cell(hide_code=True)
def b06_totient(C, add_player, go, grid_pq, mo, style):
    # B6. Book: Examples 7.12 and 7.13 (the Chinese remainder grid), redone for 3 x 11.
    def _grid_figure(p, q):
        """1, ..., n placed at (row x mod p, column x mod q), then row 0 and column 0
        crossed out. Cell values: 0 empty, 1 placed, 2 crossed out, 3 survives."""
        n = p * q

        def state(placed, stage):
            z = [[0] * q for _ in range(p)]
            text = [[""] * q for _ in range(p)]
            for x in range(1, placed + 1):
                z[x % p][x % q] = 1
                text[x % p][x % q] = str(x)
            if stage >= 1:
                z[0] = [2] * q
            if stage >= 2:
                for r in range(p):
                    z[r][0] = 2
            if stage >= 3:
                for r in range(1, p):
                    for c in range(1, q):
                        z[r][c] = 3
            return z, text

        captions = [f"cross out row 0: the multiples of {p}",
                    f"cross out column 0: the multiples of {q}",
                    f"{p - 1} rows × {q - 1} columns survive: φ({n}) = {(p - 1) * (q - 1)}"]
        frames = []
        for x in range(1, n + 1):
            z, text = state(x, 0)
            frames.append(go.Frame(name=f"x{x}", data=[go.Heatmap(z=z, text=text)], layout=dict(
                title_text=f"{x} leaves remainder {x % p} when divided by {p}, "
                           f"and {x % q} when divided by {q}")))
        for stage in (1, 2, 3):
            z, text = state(n, stage)
            for hold in range(6):
                frames.append(go.Frame(name=f"s{stage}h{hold}", data=[go.Heatmap(z=z, text=text)],
                                       layout=dict(title_text=captions[stage - 1])))

        z0, text0 = state(0, 0)
        fig = go.Figure(go.Heatmap(
            z=z0, text=text0, texttemplate="%{text}", textfont=dict(size=17, color="#ffffff"),
            x=list(range(q)), y=list(range(p)), zmin=0, zmax=3, showscale=False,
            colorscale=[[0, C["faint"]], [0.25, C["faint"]], [0.25, C["blue"]],
                        [0.5, C["blue"]], [0.5, C["muted"]], [0.75, C["muted"]],
                        [0.75, C["aqua"]], [1, C["aqua"]]],
            xgap=4, ygap=4, hoverinfo="skip"))
        fig.frames = frames
        fig.update_xaxes(title_text=f"remainder when divided by {q}", tickmode="array",
                         tickvals=list(range(q)), side="top", showgrid=False, zeroline=False)
        fig.update_yaxes(title_text=f"remainder ÷ {p}", tickmode="array",
                         tickvals=list(range(p)), autorange="reversed", showgrid=False,
                         zeroline=False, scaleanchor="x", constrain="domain")
        fig.update_layout(title_text=f"Press ▶ Play to place 1, 2, …, {n}")
        style(fig, height=135 + 56 * p, legend="none", top=90, bottom=55)
        fig.update_layout(title=dict(y=1, pad=dict(t=8)))
        return add_player(fig, duration=200)

    _p, _q = grid_pq.value
    mo.vstack([
        mo.md(rf"""
    ## Step 2: Euler's totient $\varphi(n)$

    $\varphi(n)$ counts the numbers from $1$ to $n$ that **share no factor** with $n$.
    Place $1, \ldots, {_p * _q}$ by remainders (row: $\div\, {_p}$, column: $\div\, {_q}$):
    one number per cell.
    """),
        grid_pq,
        _grid_figure(_p, _q),
    ])
    return


@app.cell(hide_code=True)
def frag_b06_formula(mo):
    mo.md(r"""
    In general $\;\varphi(pq) = (p - 1)(q - 1)$, so $\varphi(33) = 2 \times 10 = 20$. **Keep it secret too.**
    """)
    return


@app.cell(hide_code=True)
def b07_exponents(C, band, mo):
    # B7, first half. Book: Theorem 6.1 (an inverse exists iff gcd = 1).
    # Same icons and colours as the padlock slide (B3): public blue, private aqua.
    def _md(text):  # markdown (with math) at the band's own text size
        return f"<div data-size>{mo.md(text).text}</div>"

    mo.Html(
        mo.md(r"## Step 3: the public and private exponents").text
        + band("🔓", _md(r"**Public** exponent: $e = 3$"),
               _md(r"it shares no factor with $\varphi(n) = 20$"), C["blue"]).text)
    return


@app.cell(hide_code=True)
def frag_b07_inverse(C, band, mo):
    def _md(text):
        return f"<div data-size>{mo.md(text).text}</div>"

    band("🔑", _md(r"**Private** exponent $d$: $\;3d \equiv 1 \pmod{20}$"),
         _md(r"$e \cdot d$ is one more than a multiple of $20$"), C["aqua"])
    return


@app.cell(hide_code=True)
def frag_b07_exists(note):
    note(r"It exists *because* $\gcd(3, 20) = 1$. To find it: the Euclidean algorithm, "
         r"run backwards.", size="1.75rem")
    return


@app.cell(hide_code=True)
def b07b_euclid(mo):
    # B7, second half. Book: Examples 5.10 and 6.4 (Euclid, then backwards).
    # The remainder 2 is orange wherever it appears: it is the piece that gets replaced.
    mo.md(r"""
    ## Finding $d$: the Euclidean algorithm, backwards

    Divide, then divide again by the remainder:

    $$20 = 3 \cdot 6 + {\color{#eb6834} 2}, \qquad 3 = {\color{#eb6834} 2} \cdot 1 + 1$$
    """)
    return


@app.cell(hide_code=True)
def frag_b07_backwards(mo):
    mo.md(r"""
    Now backwards, replacing the remainder $2$:

    $$1 = 3 - {\color{#eb6834} 2} = 3 - {\color{#eb6834} (20 - 3 \cdot 6)} = 7 \cdot 3 - 20, \qquad \text{so } d = 7.$$
    """)
    return


@app.cell(hide_code=True)
def frag_b07_keys(cards, mo):
    mo.Html(
        "<div style='display: flex; gap: 2rem; align-items: center; flex-wrap: wrap;"
        " margin-top: 1rem'>"
        + cards([("(33, 3)", "public key (n, e)", "give it to everyone"),
                 ("7", "private key d", "only you")]).text
        # OPTIONAL (B7b): the note beside the cards.
        + "<div data-size style='flex: 1; min-width: 16rem; font-size: 1.35rem'>"
        + mo.md(r"Real keys almost always use $e = 65537 = 2^{16} + 1$: locking takes "
                r"16 squarings and one multiplication.").text
        + "</div></div>")
    return


@app.cell(hide_code=True)
def b08_lock(mo):
    # B8 and B9. Book: Example 8.23.
    mo.md(r"""
    ## Lock and unlock

    $$\text{lock: } c \equiv m^e \pmod n \qquad\qquad \text{unlock: } m \equiv c^d \pmod n$$
    """)
    return


@app.cell(hide_code=True)
def frag_b08_lock4(mo):
    mo.md(r"""
    **Lock** the message $m = 4$:

    $$4^3 = 64 = 33 + 31, \qquad\text{so } c = 31.$$

    <small>Real systems also add random padding to the message first.</small>
    """)
    return


@app.cell(hide_code=True)
def frag_b09_unlock(mo):
    mo.md(r"""
    **Unlock** $c = 31$ with $d = 7$. Since $31 = 33 - 2$,

    $$31^7 \equiv (-2)^7 = -128 \pmod{33}$$
    """)
    return


@app.cell(hide_code=True)
def frag_b09_home(mo):
    mo.md(r"""
    $$-128 + 4 \cdot 33 = 4 \quad\checkmark$$

    The message comes home.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    _primes = {str(k): k for k in (3, 5, 7, 11, 13)}
    pick_p = mo.ui.dropdown(_primes, value="3", label="$p$")
    pick_q = mo.ui.dropdown(_primes, value="11", label="$q$")
    return pick_p, pick_q


@app.cell(hide_code=True)
def _(math, mo, pick_p, pick_q):
    toy_p, toy_q = pick_p.value, pick_q.value
    toy_n = toy_p * toy_q
    toy_phi = (toy_p - 1) * (toy_q - 1)
    _choices = [k for k in range(3, max(toy_phi, 4)) if math.gcd(k, toy_phi) == 1][:15] or [3]
    pick_e = mo.ui.dropdown({str(k): k for k in _choices},
                            value="3" if 3 in _choices else str(_choices[0]), label="$e$")
    pick_m = mo.ui.slider(0, toy_n - 1, value=min(4, toy_n - 1), label="message $m$",
                          show_value=True, full_width=True)
    return pick_e, pick_m, toy_n, toy_p, toy_phi, toy_q


@app.cell(hide_code=True)
def b09_try(C, go, mo, pick_e, pick_m, pick_p, pick_q, style, toy_n, toy_p, toy_phi,
            toy_q):
    # Interactive: a toy key of your own, and the whole scramble at once.
    def _wiring(n, e, m):
        """Every message m (top) joined to its ciphertext m^e mod n (bottom)."""
        locked = [pow(x, e, n) for x in range(n)]
        lx, ly = [], []
        for x, c in enumerate(locked):
            lx += [x, c, None]
            ly += [1, 0, None]
        size = 9 if n <= 40 else 6 if n <= 80 else 4
        fig = go.Figure([
            go.Scatter(x=lx, y=ly, mode="lines", line=dict(color=C["faint"], width=1),
                       hoverinfo="skip", showlegend=False),
            go.Scatter(x=list(range(n)), y=[1] * n, mode="markers", name="message m",
                       marker=dict(color=C["blue"], size=size),
                       hovertemplate="m = %{x}<extra></extra>"),
            go.Scatter(x=list(range(n)), y=[0] * n, mode="markers", name="ciphertext c",
                       marker=dict(color=C["aqua"], size=size),
                       hovertemplate="c = %{x}<extra></extra>"),
            go.Scatter(x=[m, locked[m]], y=[1, 0], mode="lines+markers",
                       name=f"m = {m} locks to c = {locked[m]}",
                       line=dict(color=C["orange"], width=4),
                       marker=dict(color=C["orange"], size=size + 6), hoverinfo="skip"),
        ])
        fig.update_xaxes(range=[-1, n], showgrid=False, zeroline=False,
                         title_text=f"0 to {n - 1}")
        fig.update_yaxes(range=[-0.3, 1.3], tickmode="array", tickvals=[0, 1],
                         ticktext=["c", "m"], showgrid=False, zeroline=False)
        return style(fig, height=360, top=40, bottom=55)

    if toy_p == toy_q:
        _out = mo.callout(mo.md("Pick two **different** primes."), kind="warn")
    else:
        _e, _m = pick_e.value, pick_m.value
        _d = pow(_e, -1, toy_phi)
        _c = pow(_m, _e, toy_n)
        _out = mo.hstack([
            mo.vstack([
                mo.hstack([pick_p, pick_q, pick_e], justify="start", gap=1.5),
                pick_m,
                mo.md(rf"""
    - $n = {toy_p} \times {toy_q} = {toy_n}$
    - secret: $\varphi(n) = {toy_p - 1} \times {toy_q - 1} = {toy_phi}$
    - $d = {_d}$, since ${_e} \times {_d} \equiv 1 \pmod{{{toy_phi}}}$
    - lock: $\;{_m}^{{{_e}}} \equiv {_c} \pmod{{{toy_n}}}$
    - unlock: $\;{_c}^{{{_d}}} \equiv {pow(_c, _d, toy_n)} \pmod{{{toy_n}}}$ &nbsp; ✓
    """),
                mo.md("<small>Every ciphertext comes from exactly one message, so "
                      "nothing is lost: unlocking undoes the scramble.</small>"),
            ], gap=1),
            _wiring(toy_n, _e, _m),
        ], widths=[1.1, 1.3], align="start", gap=1.5)

    mo.vstack([mo.md("## Try it: a toy key of your own"), _out])
    return


@app.cell(hide_code=True)
def b10_euler(mo):
    # B10 and B11. Book: Theorem 8.10, Examples 8.18 and 8.23.
    mo.md(r"""
    ## Why unlocking undoes locking: Euler's theorem

    If $m$ shares no factor with $n$, then

    $$m^{\varphi(n)} \equiv 1 \pmod n.$$
    """)
    return


@app.cell(hide_code=True)
def frag_b10_check(mo):
    mo.md(r"""
    **Check it on 33:**

    $$2^{10} = 1024 = 31 \cdot 33 + 1, \qquad\text{so}\qquad 2^{20} = \left(2^{10}\right)^2 \equiv 1 \pmod{33}$$
    """)
    return


@app.cell(hide_code=True)
def frag_b11_proof(mo):
    mo.md(r"""
    We chose $ed = 1 + k\,\varphi(n)$ (here $3 \cdot 7 = 21 = 1 + 20$). So

    $$c^d \equiv m^{ed} = m \cdot \left(m^{\varphi(n)}\right)^k \equiv m \cdot 1^k = m \pmod n$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    power_m = mo.ui.slider(2, 32, value=2, label="$m$", show_value=True, full_width=True)
    return (power_m,)


@app.cell(hide_code=True)
def b11_powers(C, go, math, mo, power_m, repeat_length, style):
    # Interactive: the powers of m mod 33 come back around; at k = ed = 21 they return to m.
    def _powers_figure(m, n=33, ed=21, top_k=42):
        ks = list(range(top_k + 1))
        vals = [pow(m, k, n) for k in ks]
        ones = [k for k in ks if vals[k] == 1]
        fig = go.Figure([
            go.Scatter(x=ks, y=vals, mode="lines+markers", name=f"{m}^k mod {n}",
                       line=dict(color=C["faint"], width=1.5),
                       marker=dict(color=C["blue"], size=8),
                       hovertemplate=f"{m}^%{{x}} ≡ %{{y}} (mod {n})<extra></extra>"),
            go.Scatter(x=ones, y=[1] * len(ones), mode="markers", name="remainder 1",
                       marker=dict(color=C["aqua"], size=14, symbol="circle-open",
                                   line=dict(width=3)), hoverinfo="skip"),
            go.Scatter(x=[ed], y=[vals[ed]], mode="markers", name=f"k = ed = {ed}: back to m",
                       marker=dict(color=C["orange"], size=16, symbol="star"),
                       hoverinfo="skip"),
        ])
        for k in (20, 40):
            fig.add_vline(x=k, line=dict(color=C["muted"], width=1, dash="dot"),
                          annotation_text=f"k = {k}", annotation_position="top")
        fig.update_xaxes(title_text="power k", range=[-0.5, top_k + 0.5], dtick=5)
        fig.update_yaxes(title_text=f"remainder mod {n}", range=[-1.5, n + 1.5])
        return style(fig, height=370, top=50, bottom=50)

    _m = power_m.value
    _t = repeat_length(_m, 33)
    if math.gcd(_m, 33) == 1:
        _note = (rf"${_m}$ shares no factor with $33$: the powers repeat every ${_t}$ steps, "
                 rf"and ${_t}$ divides $20$. So ${_m}^{{20}} \equiv 1$ and ${_m}^{{21}} \equiv {_m}$.")
    else:
        _note = (rf"${_m}$ shares the factor ${math.gcd(_m, 33)}$ with $33$: no power is $1$, "
                 rf"but the powers still repeat every ${_t}$ steps, so ${_m}^{{21}} \equiv {_m}$ anyway.")
    mo.vstack([
        mo.md(r"## Watch the powers come back around"),
        power_m,
        _powers_figure(_m),
        mo.md(_note),
    ])
    return


@app.cell(hide_code=True)
def b12_shared(mo):
    # OPTIONAL (B12). Book: Example 8.23's second case, Section 6.3.
    mo.md(r"""
    ## What if the message shares a factor with $n$?

    It still decrypts, by the Chinese remainder theorem. Take $m = 6$:

    $$6^3 = 216 \equiv 18 \pmod{33}, \qquad 18^7 \equiv 6 \pmod{33} \quad\checkmark$$
    """)
    return


@app.cell(hide_code=True)
def frag_b12_leak(mo):
    mo.md(r"""
    But then anyone can compute $\gcd(18, 33) = 3$: **a secret prime, given away.**
    """)
    return


@app.cell(hide_code=True)
def frag_b12_chance(mo):
    mo.md(r"""
    For a real key, the chance of that happening by accident: **less than 1 in $10^{307}$.**
    """)
    return


@app.cell(hide_code=True)
def part2(part_map):
    part_map(2)
    return


@app.cell(hide_code=True)
def b13_attacker(mo):
    mo.md(r"""
    ## Be the attacker

    You see the public key $n = 33$, $e = 3$. To unlock messages you need $d$,
    and finding $d$ takes $\varphi(n)$.
    """)
    return


@app.cell(hide_code=True)
def frag_b13_chain(C, flow, mo):
    mo.Html(
        mo.md(r"If you can **factor** $n$, it's easy:").text
        + flow([("1. factor n", r"$33 = 3 \times 11$", C["blue"]),
                ("2. Euler's totient", r"$\varphi = 2 \times 10 = 20$", C["aqua"]),
                ("3. Euclid, backwards", r"$d = 7$", C["orange"])]).text)
    return


@app.cell(hide_code=True)
def b14_backwards(mo):
    # B14. Book: Section 4.5 (Vieta).
    mo.md(r"""
    ## It works backwards too

    Suppose you knew $\varphi(n)$. Since $\varphi(n) = (p - 1)(q - 1) = n - (p + q) + 1$,
    """)
    return


@app.cell(hide_code=True)
def frag_b14_sum(mo):
    mo.md(r"""
    $$p + q = n - \varphi(n) + 1 = 33 - 20 + 1 = 14$$
    """)
    return


@app.cell(hide_code=True)
def frag_b14_vieta(mo):
    mo.md(r"""
    Sum $14$, product $33$: by **Vieta's formulas**, $p$ and $q$ are the roots of

    $$x^2 - 14x + 33 = (x - 3)(x - 11)$$

    So finding $\varphi(n)$ is **exactly as hard as factoring** $n$.
    """)
    return


@app.cell(hide_code=True)
def b15_hard(mo, note):
    mo.Html(
        mo.md("## How hard is factoring?").text
        + note(r"**One honest caveat.** Nobody has proved that reading an RSA message "
               r"*requires* factoring (Michael Rabin, 1979). It's still open.").text)
    return


@app.cell(hide_code=True)
def frag_b16_schoolbook(big, mo):
    mo.Html(
        mo.md(r"**The schoolbook way:** try every divisor up to $\sqrt n$. For a 617-digit "
              r"$n$, that's about").text
        + big(r"$10^{308}$ divisions", size="3.4rem", center=True).text)
    return


@app.cell(hide_code=True)
def b17_challenge(mo):
    mo.md(r"""
    ## A challenge from 1977

    **August 1977**, Martin Gardner's column in *Scientific American*: an RSA
    challenge with a 129-digit $n$ and a 100-dollar prize.
    """)
    return


@app.cell(hide_code=True)
def frag_b17_rivest(cards):
    cards([("40 quadrillion years", "Rivest's 1977 estimate", "to factor a number that size")])
    return


@app.cell(hide_code=True)
def frag_b17_1994(cards):
    cards([("1994", "cracked", "by about 600 volunteers on about 1,600 computers, with a newer "
                               "method (the quadratic sieve)")])
    return


@app.cell(hide_code=True)
def frag_b17_magic(big):
    # Uses big() like the cards above, so the fragments arrive in order.
    big("<span style='font-family: ui-monospace, Consolas, monospace; color: #eb6834'>"
        "THE MAGIC WORDS ARE SQUEAMISH OSSIFRAGE</span>", size="1.9rem")
    return


@app.cell(hide_code=True)
def b18_records(C, add_player, go, mo, style):
    # B18. Records: RSA-129 (1994), RSA-250 (2020), 270 digits (September 2026), RSA-2048.
    _bars = [("RSA-129<br><sub>factored 1994</sub>", 129, C["blue"], False),
             ("RSA-250<br><sub>factored 2020</sub>", 250, C["blue"], False),
             ("2026 record<br><sub>AI-written GPU code</sub>", 270, C["aqua"], False),
             ("RSA-2048<br><sub>not factored</sub>", 617, C["orange"], True)]


    def _trace(label, digits, color, hollow, shown):
        return go.Bar(
            y=[label], x=[digits if shown else 0], orientation="h",
            text=[f"{digits} digits" if shown else ""], textposition="outside",
            textfont=dict(color=color, size=16), cliponaxis=False, showlegend=False,
            marker=dict(color="rgba(0,0,0,0)" if hollow else color,
                        line=dict(color=color, width=3 if hollow else 0)),
            hoverinfo="skip")


    _fig = go.Figure([_trace(*bar, shown=False) for bar in _bars])
    _captions = ["1994: RSA-129 falls (129 digits)", "2020: RSA-250 falls (250 digits)",
                 "September 2026: the record reaches 270 digits",
                 "A standard RSA key: 617 digits, not factored"]
    _fig.frames = [go.Frame(name=f"r{k}", layout=dict(title_text=_captions[k]),
                            data=[_trace(*bar, shown=i <= k) for i, bar in enumerate(_bars)])
                   for k in range(len(_bars))]
    _fig.update_xaxes(range=[0, 720], title_text="digits")
    _fig.update_yaxes(autorange="reversed")
    _fig.update_layout(title_text="Press ▶ Play", bargap=0.35)
    style(_fig, height=400, legend="none", top=45, bottom=80)
    add_player(_fig, duration=1100)

    mo.vstack([
        mo.md("## The records"),
        mo.md("Today's best method: the **number field sieve** (from around 1990)."),
        _fig,
    ])
    return


@app.cell(hide_code=True)
def frag_b18_ai(mo):
    mo.md(r"""
    This autumn's AI help went into **faster code** for graphics chips, **not a faster method.**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    key_digits = mo.ui.slider(100, 650, value=617, label="key size (digits)",
                              show_value=True, full_width=True)
    return (key_digits,)


@app.cell(hide_code=True)
def b19_work(C, RECORD_DIGITS, go, in_words, key_digits, math, mo, style, vs_record):
    # B19. Rough estimate: the sieve's formula with its small correction term dropped
    # (617 digits: about 3.5e10 times the record's work; 309 digits: about 31 times).
    _d = key_digits.value
    _xs = list(range(100, 651, 5))
    _marks = [(129, "RSA-129"), (250, "RSA-250"), (RECORD_DIGITS, "record"),
              (309, "1024-bit keys"), (617, "2048-bit keys")]
    _fig = go.Figure([
        go.Scatter(x=_xs, y=[vs_record(x) for x in _xs], mode="lines",
                   line=dict(color=C["blue"], width=3), name="rough work",
                   hovertemplate="%{x} digits: %{y:.2g} times the record<extra></extra>"),
        go.Scatter(x=[x for x, _ in _marks], y=[vs_record(x) for x, _ in _marks],
                   mode="markers+text", text=[t for _, t in _marks],
                   textposition=["bottom right", "top left", "bottom right", "top left",
                                 "top left"], marker=dict(color=C["ink2"], size=9),
                   textfont=dict(color=C["ink2"]), hoverinfo="skip", name="keys"),
        go.Scatter(x=[_d], y=[vs_record(_d)], mode="markers", name="your key size",
                   marker=dict(color=C["orange"], size=18), hoverinfo="skip"),
    ])
    _fig.add_hline(y=1, line=dict(color=C["aqua"], width=1.5, dash="dot"),
                   annotation_text="the 2026 record", annotation_position="bottom right")
    _fig.update_yaxes(type="log", title_text="work, compared with the record",
                      exponentformat="power")
    _fig.update_xaxes(title_text="digits", range=[95, 660])
    style(_fig, height=340, legend="none", top=20, bottom=55)

    _ratio = vs_record(_d)
    _bits = round(_d / math.log10(2))
    _verdict = (f"about **{in_words(_ratio)} times** the record's work" if _ratio >= 1
                else f"about **{in_words(1 / _ratio)} times less** work than the record")
    mo.vstack([
        mo.md("## How much further to 617 digits?"),
        key_digits,
        mo.md(f"**{_d} digits** (about {_bits:,} bits): {_verdict} "
              "<small>(rough estimate, from the sieve's usual formula)</small>"),
        _fig,
    ])
    return


@app.cell(hide_code=True)
def frag_b19_quote(C, note):
    note(r"""*"does not impact the security of deployed RSA-2048 keys"* &nbsp;·&nbsp; """
         r"""*"RSA-1024 keys are vulnerable to many actors with data center-level fleets of """
         r"""GPUs"* <small>(Stephen A. Weis, who set the 270-digit record, September """
         r"""2026)</small>""", C["blue"], size="1.1rem")
    return


@app.cell(hide_code=True)
def part3(part_map):
    part_map(3)
    return


@app.cell(hide_code=True)
def b20_fermat(mo):
    # B20. Book: difference of squares (Section 3.2).
    mo.md(r"""
    ## Where real keys break: careless key making

    $$8051 = \;?$$
    """)
    return


@app.cell(hide_code=True)
def frag_b20_square(mo):
    mo.md(r"""
    The first square above it:

    $$90^2 = 8100 = 8051 + 49 = 8051 + 7^2$$
    """)
    return


@app.cell(hide_code=True)
def frag_b20_split(mo):
    mo.md(r"""
    $$8051 = 90^2 - 7^2 = (90 - 7)(90 + 7) = 83 \times 97$$
    """)
    return


@app.cell(hide_code=True)
def frag_b20_close(mo):
    mo.md(r"""
    **Fermat**, around 1643. Instant whenever the two primes are **close together**.
    """)
    return


@app.cell(hide_code=True)
def b21_printers(mo):
    # B21. Hanno Bock, fermatattack.secvuln.info; CVE-2022-26320 (2022-03-14).
    mo.md(r"""
    ## 2022: printers

    Security researcher **Hanno Böck** ran Fermat's method on public RSA keys
    found on the internet.
    """)
    return


@app.cell(hide_code=True)
def frag_b21_fell(C, band):
    band("🖨", "Keys made by some Canon and Fujifilm printers fell",
         "Fermat's method, from around 1643, was enough.", C["orange"])
    return


@app.cell(hide_code=True)
def frag_b21_cause(C, band):
    band("≈", "The cause: the second prime was picked close to the first",
         "A flaw in the crypto library inside the printers (CVE-2022-26320).", C["blue"])
    return


@app.cell(hide_code=True)
def _(mo):
    fermat_case = mo.ui.dropdown(
        {"8051 (from before)": "toy", "a full-size key (617 digits), made carelessly": "big"},
        value="a full-size key (617 digits), made carelessly", label="factor")
    another_key = mo.ui.button(value=0, on_click=lambda v: v + 1,
                               label="make another careless key")
    return another_key, fermat_case


@app.cell(hide_code=True)
def b21_demo(another_key, careless_key, digits_box, fermat, fermat_case, mo, time):
    # Interactive: Fermat's method on a real-size key whose primes are close together.
    if fermat_case.value == "toy":
        _p, _q = 83, 97
    else:
        _p, _q = careless_key(2022 + another_key.value)
    _n = _p * _q
    _start = time.perf_counter()
    _tries, _found = fermat(_n)
    _ms = (time.perf_counter() - _start) * 1000
    _sp, _sq = str(_p), str(_q)
    _same = next((i for i, (a, b) in enumerate(zip(_sp, _sq)) if a != b), len(_sp))
    _steps = "one try" if len(_tries) == 1 else f"{len(_tries)} tries"
    _when = "under a millisecond" if _ms < 1 else f"{_ms:.0f} ms"

    _key = mo.vstack([
        mo.md(f"**The public key $n$** ({len(str(_n))} digits):"),
        digits_box(str(_n), size="0.86rem"),
    ], gap=0.5)
    _result = mo.vstack([
        mo.md(rf"""
    **Fermat's method:** start at $x = \lceil \sqrt n\,\rceil$ and check whether $x^2 - n$ is a
    perfect square. Here it is after **{_steps}**, in **{_when}**, so
    $n = (x - y)(x + y)$ with:
    """),
        mo.md(f"$p$ ({len(_sp)} digits):"),
        digits_box(_sp, lit=_same, size="0.86rem"),
        mo.md(f"$q$ ({len(_sq)} digits):"),
        digits_box(_sq, lit=_same, size="0.86rem"),
        mo.md(f"<small>The first **{_same} digits** of $p$ and $q$ (orange) are the same: "
              "the primes are close together.</small>"),
    ], gap=0.4)
    _check = "✓ $p \\times q = n$" if _found and _found[0] * _found[1] == _n else ""
    mo.vstack([
        mo.md("## Try it: break a careless key"),
        mo.hstack([fermat_case, another_key], justify="start", gap=1.5),
        _key,
        _result,
        mo.md(_check),
    ], gap=0.8)
    return


@app.cell(hide_code=True)
def b22_shared(mo):
    # OPTIONAL (B22) and CHECK the year: Heninger, Durumeric, Wustrow, Halderman
    # (factorable.net; 0.50% of TLS hosts, 0.03% of SSH hosts).
    mo.md(r"""
    ## Another trap: shared primes

    Two keys that share a prime: **one gcd breaks both.**

    $$8051 = 83 \times 97, \qquad 7387 = 83 \times 89$$
    """)
    return


@app.cell(hide_code=True)
def frag_b22_euclid(mo):
    mo.md(r"""
    $$8051 = 1 \cdot 7387 + 664, \qquad 7387 = 11 \cdot 664 + 83, \qquad 664 = 8 \cdot 83$$

    so $\gcd(8051, 7387) = 83$.
    """)
    return


@app.cell(hide_code=True)
def frag_b22_2012(mo):
    mo.md(r"""
    **2012:** researchers recovered private keys for **0.5%** of the secure web servers
    they scanned, because devices with poor random numbers had reused primes.
    <small>(Heninger, Durumeric, Wustrow, Halderman)</small>
    """)
    return


@app.cell(hide_code=True)
def b23_quantum(C, band, mo):
    # B23. Gidney, arXiv:2505.15917 (May 2025); Gidney and Ekera, Quantum 5, 433 (2021).
    mo.Html(
        mo.md(r"## The biggest implication: quantum computers").text
        + band("1994", "Peter Shor: a large enough quantum computer could factor quickly",
               "The method is proved. What's missing is the machine.", C["blue"]).text)
    return


@app.cell(hide_code=True)
def frag_b23_gidney(C, band):
    band("2025", "Craig Gidney (Google), an estimate: 2048-bit RSA in under a week",
         "on a machine with under a million noisy qubits (the 2019 estimate: about 20 "
         "million)", C["aqua"])
    return


@app.cell(hide_code=True)
def frag_b23_built(note):
    note(r"**Built so far:** nothing close.", size="2rem")
    return


@app.cell(hide_code=True)
def b24_switch(mo):
    # B24 and CHECK: NIST IR 8547's final dates.
    mo.md(r"""
    ## Why it matters already

    **Record now, decrypt later:** a message recorded today could be read years from now.
    So the switch has already started.
    """)
    return


@app.cell(hide_code=True)
def frag_b24_timeline(C, go, style):
    _events = [("2024-08-13", "Aug 2024<br>NIST's new standards<br>(no factoring)", C["aqua"], 1),
               ("2025-05-21", "May 2025<br>Gidney's estimate", C["blue"], -1),
               ("2026-12-01", "today", C["ink"], 1),
               ("2030-12-31", "after 2030<br>RSA deprecated", C["orange"], -1),
               ("2035-12-31", "after 2035<br>RSA disallowed", C["orange"], 1)]
    _fig = go.Figure([
        go.Scatter(x=["2024-01-01", "2036-06-30"], y=[0, 0], mode="lines",
                   line=dict(color=C["axis"], width=3), hoverinfo="skip"),
        go.Scatter(x=[d for d, *_ in _events], y=[0] * len(_events), mode="markers",
                   marker=dict(color=[c for _, _, c, _ in _events], size=16),
                   hoverinfo="skip"),
    ])
    for _date, _label, _color, _side in _events:
        _fig.add_annotation(x=_date, y=0, text=_label, showarrow=True, arrowhead=0,
                            arrowcolor=_color, ax=0, ay=-60 * _side,
                            font=dict(color=_color, size=18))
    _fig.update_yaxes(visible=False, range=[-1.6, 1.6])
    _fig.update_xaxes(showgrid=False, dtick="M12", tickformat="%Y")
    style(_fig, height=380, legend="none", top=10, bottom=40)
    return


@app.cell(hide_code=True)
def b25_lattice(C, band, mo):
    # OPTIONAL (B25) and CHECK: one-day-old news (2026-11-30). Cut together with B1.
    mo.Html(
        mo.md(r"## The replacements are being tested too").text
        + band("Nov 30", "Anthropic releases a quantum attack on the lattice problems behind "
               "the new standards", "That was the real story behind the rumour.",
               C["orange"]).text)
    return


@app.cell(hide_code=True)
def frag_b25_cost(C, band):
    band("✓", "Cryptographers: far too costly to run", "So the new standards still stand.",
         C["aqua"])
    return


@app.cell(hide_code=True)
def b26_meaning(mo):
    mo.md(r"""
    ## What it all means
    """)
    return


@app.cell(hide_code=True)
def frag_b26_safe(C, band):
    band("✓", "617-digit keys, properly made: out of reach",
         "AI or not: this autumn's records change nothing here.", C["aqua"])
    return


@app.cell(hide_code=True)
def frag_b26_risk(C, band):
    band("!", "1024-bit keys and carelessly made keys: at risk",
         "1024 bits: about 30 times the record's work. Careless primes: one Fermat step, "
         "or one gcd.", C["orange"])
    return


@app.cell(hide_code=True)
def frag_b26_quantum(C, band):
    # CHECK: NIST IR 8547's final dates.
    band("→", "Quantum computers: the switch has started",
         "New standards that don't rely on factoring (2024); NIST's plan disallows RSA "
         "after 2035.", C["blue"])
    return


@app.cell(hide_code=True)
def frag_b26_bet(big):
    # Uses big() like the bands above, so all four fragments on this slide arrive in
    # notebook order (reveal.js numbers fragments in the order their outputs arrive).
    big(r"""
    $$p, q \;\longrightarrow\; n: \text{ an instant} \qquad\qquad n \;\longrightarrow\; p, q: \text{ no known fast method}$$

    **1977 to 2026:** forty-nine years in, the bet still holds.
    """, size="1.8rem")
    return


@app.cell(hide_code=True)
def b27_book(cards, mo):
    # OPTIONAL (B27).
    mo.Html(
        mo.md(r"## The full proof").text
        + cards([("Example 8.23", "Olympiad Number Theory, 4th edition",
                  "including what happens when the message shares a factor with n")]).text)
    return


@app.cell(hide_code=True)
def sources(mo):
    mo.md(r"""
    ## Sources

    <small>

    - R. Rivest, A. Shamir, L. Adleman, "A Method for Obtaining Digital Signatures and
      Public-Key Cryptosystems" (1977/78). M. Rabin, MIT LCS/TR-212 (1979).
    - RSA-129: M. Gardner, *Scientific American* (August 1977); D. Atkins, M. Graff,
      A. Lenstra, P. Leyland (1994).
    - The 270-digit record: S. A. Weis, saweis.net/posts/rsa-896.html (September 2026).
    - H. Böck, "Fermat Factorization in the Wild", Cryptology ePrint 2023/026;
      fermatattack.secvuln.info; CVE-2022-26320.
    - N. Heninger, Z. Durumeric, E. Wustrow, J. A. Halderman, factorable.net.
    - C. Gidney, "How to factor 2048 bit RSA integers with less than a million noisy
      qubits", arXiv:2505.15917 (2025).
    - NIST FIPS 203, 204, 205 (August 2024); NIST IR 8547.
    - The math: J. Stevens, *Olympiad Number Theory*, 4th ed., Example 8.23.

    </small>
    """)
    return


if __name__ == "__main__":
    app.run()
