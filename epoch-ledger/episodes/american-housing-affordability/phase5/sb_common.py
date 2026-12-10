"""Shared vocabulary for the Episode 006 storyboard (Phase 5). Data only; build_storyboard.py turns it into
scene_plan.json and STORYBOARD.md."""

# What a viewer is looking at. Every data-bearing element carries one of these on screen (viewer-facing wording in
# BADGE_TEXT), so a modeled calculation is never read as an observation and a metaphor never as a measurement.
BADGES = {
    "M":  ("Measured data", "a published statistic or a ratio of two published statistics; source on screen"),
    "MD": ("Modeled calculation", "the down-payment clock and payment-share illustrations: what-if arithmetic on medians, never observed behaviour"),
    "E":  ("Modeled estimate", "PITI using 2023 American Housing Survey tax and insurance ratios"),
    "IL": ("Historical illustration", "a drawn period setting or stand-in person; not a real family, place or brand"),
    "C":  ("Conceptual metaphor", "the hourglass, the two walls, the receding door, the overlays on a price: never scaled to data"),
    "D":  ("Primary document", "a public-domain government record shown as itself, cited"),
    "I":  ("Inferred", "a mechanism the data imply but do not count (lock-in's effect on listings)"),
    "R":  ("Research review", "findings GAO reports from studies it reviewed; not a measurement of the 2020s"),
}
BADGE_TEXT = {"M": "Data", "MD": "Model", "E": "Estimate", "IL": "Illustration", "C": "Concept · not to scale",
              "D": "Document", "I": "Inferred · not measured", "R": "Research review · GAO"}

SRC = {
    "NRS": "U.S. Census Bureau, New Residential Sales (median new home sold)",
    "H5": "U.S. Census Bureau, CPS ASEC Table H-5 (median household income)",
    "H6": "U.S. Census Bureau, CPS ASEC Table H-6 (household income by region)",
    "H12": "U.S. Census Bureau, CPS ASEC Table H-12 (households by number of earners)",
    "P38": "U.S. Census Bureau, CPS ASEC Table P-38 (full-time, year-round earnings)",
    "CHARS": "U.S. Census Bureau, Characteristics of New Housing",
    "NRC": "U.S. Census Bureau, New Residential Construction",
    "HH1": "U.S. Census Bureau, CPS Table HH-1 (households)",
    "HVS": "U.S. Census Bureau, Housing Vacancies and Homeownership, Table 15",
    "MIRS": "FHFA, Monthly Interest Rate Survey, Table 10 (to 2018)",
    "NMDB": "FHFA, National Mortgage Database (2019 on; outstanding loans)",
    "HPI": "FHFA House Price Index (repeat sales)",
    "CPI": "BLS, CPI-U, U.S. city average, annual averages",
    "PPI": "BLS, Producer Price Index, residential construction inputs (materials)",
    "AHS": "U.S. Census Bureau / HUD, American Housing Survey 2023 (tax and insurance ratios)",
    "FOMC": "Board of Governors of the Federal Reserve System, FOMC meeting transcript, 6 Oct 1979 (public domain)",
    "GAO24": "U.S. GAO, GAO-24-106643 (May 2024)",
    "GAO24U": "Urban Institute data, as reported by U.S. GAO, GAO-24-106643 (May 2024)",
    "GAO26": "U.S. GAO analysis of ICE property records, GAO-26-108675 (Mar 2026)",
    "MODEL": "Model: 20% down on the median new home ÷ 10% of median household income a year; no interest; prices and pay held still",
    "PI": "Illustration: principal and interest, 20% down, 30-year fixed at the year's average rate",
}

TECH_PEOPLE = "peeps"
