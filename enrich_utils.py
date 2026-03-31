import csv, json
from pathlib import Path

OUTPUT_DIR = Path("output")

def normalize_description(text: str) -> str:
    return " ".join(text.strip().split()).capitalize()

def classify_industry(text: str) -> str:
    t = text.lower()
    if any(w in t for w in ["logistics", "warehouse", "supply chain"]): return "Logistics"
    if any(w in t for w in ["software", "automation", "platform", "tools"]): return "Software"
    if any(w in t for w in ["food", "packaged", "distribution"]): return "Food & Beverage"
    return "Other"

def quality_score(company_name: str, description: str, website: str) -> int:
    score = 0
    if company_name and len(company_name) > 3: score += 30
    if description and len(description) > 20: score += 40
    if website and "." in website: score += 30
    return score

def export_outputs(records):
    OUTPUT_DIR.mkdir(exist_ok=True)
    (OUTPUT_DIR/"enriched_data.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    with (OUTPUT_DIR/"enriched_data.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        writer.writeheader(); writer.writerows(records)
