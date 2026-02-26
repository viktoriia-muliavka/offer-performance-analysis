import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")

# original large files
CLICKS = DATA_DIR / "Clicks.csv"
POSTBACKS = DATA_DIR / "Postbacks.csv"
OFFERS = DATA_DIR / "Offers.csv"
SOURCES = DATA_DIR / "Source.csv"

# sample size
N_CLICKS = 2000


print("Loading datasets...")

clicks = pd.read_csv(CLICKS)
postbacks = pd.read_csv(POSTBACKS)
offers = pd.read_csv(OFFERS)
sources = pd.read_csv(SOURCES)

print("Creating click sample...")
sample_clicks = clicks.sample(
    n=min(N_CLICKS, len(clicks)),
    random_state=42
)

# keep only related postbacks
if "click_id" in postbacks.columns:
    sample_postbacks = postbacks[
        postbacks["click_id"].isin(sample_clicks["click_id"])
    ]
else:
    sample_postbacks = postbacks.sample(
        n=min(500, len(postbacks)),
        random_state=42
    )

# keep referenced offers/sources
sample_offers = offers[
    offers["offer_id"].isin(sample_clicks["offer_id"])
]

sample_sources = sources[
    sources["source_id"].isin(sample_clicks["source_id"])
]

print("Saving samples...")

sample_clicks.to_csv(DATA_DIR / "sample_clicks.csv", index=False)
sample_postbacks.to_csv(DATA_DIR / "sample_postbacks.csv", index=False)
sample_offers.to_csv(DATA_DIR / "sample_offers.csv", index=False)
sample_sources.to_csv(DATA_DIR / "sample_sources.csv", index=False)

print("✅ Samples created successfully")