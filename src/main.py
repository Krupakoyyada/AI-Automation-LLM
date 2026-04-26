import pandas as pd
from ai_engine import AIEngine

# ----------------------------
# LOAD DATASET
# ----------------------------
file_path = "D:\Downloads\AI automation\Data\survey.csv"
df = pd.read_csv(file_path)

print("\n📂 DATASET COLUMNS:")
print(df.columns)

# clean column names (IMPORTANT FIX)
df.columns = df.columns.str.strip()

# ----------------------------
# SAFE COLUMN HANDLING
# ----------------------------
def get_col(name_options):
    for col in name_options:
        if col in df.columns:
            return col
    return None

anxiety_col = get_col(["Anxiety Scale", "Anxiety scale", "Anxiety"])
depression_col = get_col(["Depression Scale", "Depression scale", "Depression"])
gpa_col = get_col(["Last Academic Result (GPA/CGPA)", "GPA", "CGPA"])

# convert safely
if anxiety_col:
    df[anxiety_col] = pd.to_numeric(df[anxiety_col], errors="coerce")

if depression_col:
    df[depression_col] = pd.to_numeric(df[depression_col], errors="coerce")

if gpa_col:
    df[gpa_col] = pd.to_numeric(df[gpa_col], errors="coerce")

# ----------------------------
# BASIC ANALYSIS
# ----------------------------
print("\n📊 DATA SUMMARY")

if anxiety_col:
    print("Average Anxiety:", df[anxiety_col].mean())

if depression_col:
    print("Average Depression:", df[depression_col].mean())

if gpa_col:
    print("Average GPA:", df[gpa_col].mean())

# correlation
if anxiety_col and gpa_col:
    corr = df[[anxiety_col, gpa_col]].corr().iloc[0,1]
    print("\n📉 CORRELATION")
    print("Anxiety vs GPA:", corr)

# ----------------------------
# AI INSIGHTS (Ollama)
# ----------------------------
print("\n🤖 GENERATING AI INSIGHTS...\n")

engine = AIEngine(model="phi")

prompt = f"""
You are a data analyst.
Analyze this summary:

- Avg Anxiety: {df[anxiety_col].mean() if anxiety_col else 'N/A'}
- Avg Depression: {df[depression_col].mean() if depression_col else 'N/A'}
- Avg GPA: {df[gpa_col].mean() if gpa_col else 'N/A'}
- Correlation Anxiety vs GPA: {corr if anxiety_col and gpa_col else 'N/A'}

Give:
1. Key insights
2. Patterns
3. Simple explanation for non-technical users
"""

result = engine.generate_insights(prompt)

print("🤖 AI INSIGHTS:\n")
print(result)