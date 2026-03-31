import json
import pandas as pd
from enrich_utils import classify_industry, normalize_description, quality_score, export_outputs

def load_input(path="sample_input.csv"):
    return pd.read_csv(path)

def enrich_records(df):
    records = []
    for _, row in df.iterrows():
        desc = normalize_description(str(row["raw_description"]))
        records.append({
            "company_name": row["company_name"],
            "website": row["website"],
            "raw_description": row["raw_description"],
            "normalized_description": desc,
            "industry_classification": classify_industry(desc),
            "quality_score": quality_score(row["company_name"], desc, row["website"]),
        })
    return records

if __name__ == "__main__":
    df = load_input()
    data = enrich_records(df)
    export_outputs(data)
    print(json.dumps(data, indent=2))
