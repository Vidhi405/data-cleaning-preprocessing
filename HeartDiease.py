import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\vidhi\OneDrive\Desktop\Important stuff\Projects\GitHubDatasets\heart.xls")
print("Original shape: ", df.shape)

df.columns = (
    df.columns.str.lower()
              .str.strip()
              .str.replace(" ", "_", regex=False)
              .str.replace("-", "_", regex=False)
)

if "age" in df.columns:
    df["age_group"] = pd.cut(df["age"], bins=[0,30,40,50,60,100],
                             labels=["<30","30-39","40-49","50-59","60+"], right=False)

if "chol" in df.columns:
    df["chol_category"] = pd.cut(df["chol"], bins=[0,200,240,600],
                                 labels=["normal","borderline_high","high"], right=False)

if "trestbps" in df.columns:
    df["bp_category"] = pd.cut(df["trestbps"], bins=[0,120,129,139,180,300],
                               labels=["normal","elevated","high_stage1","high_stage2","hypertensive_crisis"], right=False)

target = min(1000, len(df))
small = df.sample(n=target, random_state=42).reset_index(drop=True)
small.to_csv("Cleaned_HeartDiseaseDataset.csv", index=False)

mess = small.copy()

if "chol" in mess.columns:
    indx = mess.sample(frac=0.04, random_state=42).index
    mess.loc[indx, "chol"] = np.nan

if "oldpeak" in mess.columns:
    out = mess.sample(n=10, random_state=42).index
    mess.loc[out, "oldpeak"] = mess["oldpeak"].median() * 4

mess.to_csv("Messy_HeartDiseaseDataset.csv", index=False)

print("Saved the Datasets")