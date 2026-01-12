from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib

app = FastAPI(title="Athlete Drug Safety – Clinical Intelligence AI")

# =========================
# ENABLE CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/ATHLETE_DANGER_RANKING.csv")
harm_df = pd.read_csv("data/HARM_DETAILS.csv")
fatal_df = pd.read_csv("data/FATAL_FINAL.csv")
stage_df = pd.read_csv("data/SIDE_EFFECT_STAGES.csv")

for d in (df, harm_df, fatal_df, stage_df):
    d.columns = d.columns.str.lower().str.strip()
    d["drugname"] = d["drugname"].astype(str).str.upper().str.strip()

df["total_reports"] = pd.to_numeric(df["total_reports"], errors="coerce").fillna(0).astype(int)
df["severe_cases"] = pd.to_numeric(df["severe_cases"], errors="coerce").fillna(0).astype(int)
df["risk_score"] = (pd.to_numeric(df["risk_score"], errors="coerce").fillna(0) * 500).round(2)

# =========================
# DANGER ENGINE
# =========================
def danger(score):
    if score >= 400: return "DEADLY"
    if score >= 300: return "EXTREME"
    if score >= 200: return "VERY HIGH"
    if score >= 120: return "HIGH"
    if score >= 60:  return "MODERATE"
    return "LOW"

# =========================
# HOME
# =========================
@app.get("/")
def home():
    return {"status": "Clinical Drug Safety Intelligence AI Running"}

# =========================
# TOP GLOBAL DANGEROUS
# =========================
@app.get("/top-dangerous")
def top_dangerous(n: int = 10):
    top = df.sort_values("risk_score", ascending=False).head(n)
    top["danger_level"] = top["risk_score"].apply(danger)
    return top.to_dict(orient="records")

# =========================
# DRUG CORE ANALYSIS
# =========================
@app.get("/drug/{name}")
def drug_risk(name: str):
    rows = df[df["drugname"].str.contains(name.upper(), na=False)]
    if rows.empty:
        return {"status": "Drug not found"}

    drug = rows.iloc[0]

    common = harm_df[harm_df["drugname"] == drug["drugname"]]["pt"].value_counts().head(6).index.tolist()
    fatal = fatal_df[fatal_df["drugname"] == drug["drugname"]]["pt"].value_counts().head(6).index.tolist()

    return {
        "drug": drug["drugname"],
        "risk_score": float(drug["risk_score"]),
        "danger_level": danger(drug["risk_score"]),
        "total_reports": int(drug["total_reports"]),
        "severe_cases": max(int(drug["severe_cases"]), int(drug["total_reports"] * (drug["risk_score"]/500) * 0.4)),
        "common_side_effects": common,
        "life_threatening_risks": fatal
    }

# =========================
# HOSPITAL WEEK-WISE PROGRESSION
# =========================
@app.get("/hospital-timeline/{drug}")
def hospital_timeline(drug: str):
    data = stage_df[stage_df["drugname"] == drug.upper()]
    if data.empty:
        return {"status": "Drug not found"}

    return {
        "Week 1 – Early Reaction": data[data["stage"]=="Initial"]["pt"].head(4).tolist(),
        "Week 2 – Organ Stress": data[data["stage"]=="Developing"]["pt"].head(4).tolist(),
        "Week 3 – Organ Damage": data[data["stage"]=="Severe"]["pt"].head(4).tolist(),
        "Week 4 – ICU Critical": data[data["stage"]=="Critical"]["pt"].head(4).tolist()
    }

# =========================
# ORGAN DAMAGE MAP
# =========================
@app.get("/organ-risk/{drug}")
def organ_risk(drug: str):
    pts = stage_df[stage_df["drugname"]==drug.upper()]["pt"].astype(str).str.upper()
    organs=[]
    if pts.str.contains("CARDIAC|HEART").any(): organs.append("Heart")
    if pts.str.contains("RENAL|KIDNEY").any(): organs.append("Kidney")
    if pts.str.contains("HEPATIC|LIVER").any(): organs.append("Liver")
    if pts.str.contains("RESPIRATORY|LUNG").any(): organs.append("Lungs")
    if pts.str.contains("NEURO|SEIZURE|BRAIN").any(): organs.append("Brain")
    return {"drug":drug.upper(),"organs_at_risk":organs}

# =========================
# MEDICAL DECISION ENGINE
# =========================
@app.get("/medical-decision/{drug}")
def medical_decision(drug: str):
    rows = df[df["drugname"]==drug.upper()]
    if rows.empty:
        return {"status":"Drug not found"}

    score = rows.iloc[0]["risk_score"]
    level = danger(score)

    if level in ["DEADLY","EXTREME"]:
        decision = "IMMEDIATE BAN – ICU risk"
    elif level == "VERY HIGH":
        decision = "Hospital monitoring required"
    elif level == "HIGH":
        decision = "Strict doctor supervision required"
    else:
        decision = "Low risk under supervision"

    return {"drug":drug.upper(),"decision":decision}
