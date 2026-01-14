'''Problem:
Read "marks.csv", display:
First 5 lines
Students with marks > 80
Add a column "Passed"'''
'''
#TODO 
import pandas as pd 

df = pd.read_csv("marks.csv")
print(df.head())
top = df[df["Marks"]> 80]
print(top)
df["Passed"] = df["Marks"] >= 40
print(df)'''

import pandas as pd

# -----------------------------
# BASE CLASS
# -----------------------------
class Campaign:
    def __init__(self, clicks, impressions):
        self.clicks = clicks
        self.impressions = impressions

    @property
    def ctr(self):
        if self.impressions == 0:
            return 0
        return self.clicks / self.impressions

    # Operator Overloading (+)
    def __add__(self, other):
        total_clicks = self.clicks + other.clicks
        total_impressions = self.impressions + other.impressions
        return Campaign(total_clicks, total_impressions)


# -----------------------------
# CHILD CLASS (INHERITANCE)
# -----------------------------
class DigitalCampaign(Campaign):
    def __init__(self, name, clicks, impressions):
        super().__init__(clicks, impressions)
        self.name = name


# -----------------------------
# LOAD DATA USING PANDAS
# -----------------------------
try:
    df = pd.read_json("campaigns.json")
except FileNotFoundError:
    print("campaigns.json file not found.")
    exit()

# -----------------------------
# DISPLAY DATA
# -----------------------------
print("\n--- FIRST 5 ROWS (HEAD) ---")
print(df.head())

print("\n--- DATA SUMMARY (DESCRIBE) ---")
print(df.describe())

# -----------------------------
# CREATE OBJECTS FROM DATA
# -----------------------------
c1 = DigitalCampaign(
    df.loc[0, "cmp_name"],
    df.loc[0, "clicks"],
    df.loc[0, "impressions"]
)

c2 = DigitalCampaign(
    df.loc[1, "cmp_name"],
    df.loc[1, "clicks"],
    df.loc[1, "impressions"]
)

# -----------------------------
# COMBINE USING OPERATOR OVERLOADING
# -----------------------------
combined = c1 + c2

# -----------------------------
# DISPLAY CTR VALUES
# -----------------------------
print("\nCTR of First Campaign:", c1.ctr)
print("CTR of Second Campaign:", c2.ctr)
print("CTR of Combined Campaign:", combined.ctr)

# -----------------------------
# SAVE RESULT TO CSV
# -----------------------------
result_df = pd.DataFrame([
    {
        "Campaign": "Combined",
        "Clicks": combined.clicks,
        "Impressions": combined.impressions,
        "CTR": combined.ctr
    }
])

result_df.to_csv("combined_campaign.csv", index=False)

print("\nCombined campaign saved to combined_campaign.csv")


