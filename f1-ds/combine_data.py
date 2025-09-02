import os
import pandas as pd

DATA_DIR = "F:\DataScience_Project\f1-ds\f1-ds\data\archive"  # path to all year folders
all_dfs = []

# loop through each year folder
for year in os.listdir(DATA_DIR):
    year_path = os.path.join(DATA_DIR, year)
    races_file = os.path.join(year_path, "races.csv")

    if os.path.isfile(races_file):
        df = pd.read_csv(races_file)
        df["year"] = int(year)  # add year column
        all_dfs.append(df)

# combine everything
combined_df = pd.concat(all_dfs, ignore_index=True)

print("Combined shape:", combined_df.shape)
print(combined_df.head())

# save into one master file
combined_df.to_csv("data/all_races.csv", index=False)
print("Saved to data/all_races.csv")
