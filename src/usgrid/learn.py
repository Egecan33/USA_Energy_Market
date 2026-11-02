"""The learning path: an ordered entry point into the US market through its data.

Each step pairs one idea with one dataset, the lesson that teaches it, the command that
fetches it and what to look for. `usgrid tour` prints it. Lesson ids point at
`dashboard/content/lessons/tr/<id>.md` (English where `lessons/en/<id>.md` exists); labs
point at `dashboard/labs/<id>.js`. Step dates are examples chosen for a reason given in the
step; any recent date works for the open sources.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    n: int
    idea: str
    why: str
    read: tuple[str, ...]
    run: tuple[str, ...]
    look_for: str
    eptr2_bridge: str
    labs: tuple[str, ...] = ()


PATH: tuple[Step, ...] = (
    Step(
        1,
        "Who runs what",
        "Seven ISO/RTOs run markets; the Southeast and much of the West do not. "
        "Every later step is specific to one of them.",
        ("piyasa-haritasi", "kurumlar", "veri-haritasi",
         "vault/70 Field Guides/US Regional Markets Field Guide.md"),
        ("usgrid list", "usgrid list --operator isone"),
        "How each operator's access differs: open, key, session cookie or US-only.",
        "EPTR is one platform. The US splits it into 7 portals plus EIA, FERC, EPA and CFTC.",
    ),
    Step(
        2,
        "One price, three parts",
        "An LMP is a shadow price from an optimization: energy + congestion + loss. "
        "ISO-NE is the most open source and its files satisfy the identity exactly.",
        ("nodal-tek-fiyat", "lmp-bilesenleri", "lmp-dogrulama"),
        ("usgrid describe isone-da-lmp",
         "usgrid call isone-da-lmp --date 2026-10-01 --check --out isone_da.parquet"),
        "Zero rows failing LMP = Energy + Congestion + Loss; the hub (.H.INTERNAL_HUB) "
        "next to load zones; how far congestion moves a node from the hub.",
        "PTF is one national price. A US day-ahead price differs at every node.",
        ("lmp-3bara",),
    ),
    Step(
        3,
        "Two settlements",
        "Day-ahead fixes a financial position; real time settles only the deviation.",
        ("iki-asamali-uzlasma", "piyasa-takvimi", "scuc-sced"),
        ("usgrid call isone-da-lmp --date 2026-10-01 --out da.parquet",
         "usgrid call isone-rt-lmp-hourly --date 2026-10-01 --out rt.parquet",
         "usgrid settle --q-da 100 --p-da 50 --q-rt 125 --p-rt 48"),
        "The DA-RT spread at the same node and hour; why a virtual bid would trade it. "
        "Add --check to the RT call: on 2026-10-15 ISO-NE's prelim hourly file lacks hour 14.",
        "There is no separate imbalance price (no SMF stack, no k/l coefficients): "
        "deviations settle at the real-time LMP.",
        ("iki-uzlastirma", "sanal-teklif"),
    ),
    Step(
        4,
        "Time and versions",
        "Prices come in versions (prelim, final, corrected) and on operator clocks. "
        "2026-11-01 was a fall-back day: 25 hours, 300 five-minute intervals.",
        ("surum-saat-tuzaklari", "uzlasma-takvimi"),
        ("usgrid call miso-rt-lmp-hourly-prelim --date yesterday --ledger",
         "usgrid call miso-rt-lmp-hourly-final --date 2026-10-28 --check"),
        "MISO keeps EST all year (24 hours even on 2026-11-01); prelim files disappear "
        "when finals arrive, so only the ledger keeps them.",
        "GDDK revises after the fact; US operators re-issue whole price files on a calendar.",
    ),
    Step(
        5,
        "Congestion and FTRs",
        "Binding constraints set the congestion component; the money they collect funds "
        "financial transmission rights.",
        ("ftr-temelleri", "arr-fonlama", "ceza-faktorleri"),
        ("usgrid call miso-constraints-da --date 2026-10-01 --out bc.parquet",),
        "Which constraints bind most hours, and their shadow prices against the "
        "congestion components from step 2.",
        "Turkey prices congestion outside the price (redispatch orders). The US prices it.",
        ("ftr-getirisi",),
    ),
    Step(
        6,
        "Reserves and scarcity",
        "Energy and reserves clear together, so scarcity shows up inside the energy price.",
        ("ortak-optimizasyon", "rezerv-egrileri", "ercot-kitlik"),
        ("usgrid call ercot-as-prices --date 2026-10-01",),
        "ERCOT needs a US network; from elsewhere use the lesson's worked example.",
        "YAL/YAT instructions vs. co-optimized reserve prices.",
        ("rezerv-kitlik",),
    ),
    Step(
        7,
        "Capacity",
        "PJM, MISO, NYISO and ISO-NE buy reliability in auctions; ERCOT does not.",
        ("rpm-muzayede", "rpm-talep-egrisi", "miso-pra", "nyiso-isone-kapasite"),
        ("usgrid call nyiso-capacity-prices --date 2026-10-01",
         "usgrid capacity --price 325 --fpr 0.9401 --load-factor 0.6"),
        "$325/MW-day is about $21/MWh for a 60% load-factor customer.",
        "Turkey's capacity mechanism pays by formula; PJM clears an auction on a demand curve.",
        ("vrr-egrisi", "zirve-yuku"),
    ),
    Step(
        8,
        "The federal layer",
        "EIA, FERC, EPA and CFTC publish named, slower data that no ISO does.",
        ("federal-veri",),
        ("usgrid call eia-930-grid-monitor",),
        "Demand vs net generation minus interchange; it does not balance in most PJM hours.",
        "FERC EQR publishes prices of bilateral trades, which EPTR does not.",
    ),
    Step(
        9,
        "Fuel sets the margin",
        "Gas sets the marginal price in most hours; Henry Hub and basis are the inputs.",
        ("henry-hub", "gaz-bazi", "gazdan-lmp-ye", "spark-isi-orani"),
        ("usgrid call eia-henry-hub --date 2026-10-01 --end 2026-10-31",),
        "Spark spread = power price - heat rate x gas price.",
        "BOTAŞ sells regulated gas; US gas trades daily at hundreds of hubs.",
        ("spark-spread",),
    ),
)
