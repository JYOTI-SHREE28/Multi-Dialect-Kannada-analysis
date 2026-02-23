import pandas as pd

# ---------------------------------
# CONFIG
# ---------------------------------
INPUT_FILE = "dialect_root_words.xlsx"
OUTPUT_FILE = "dialect_similarity.xlsx"
SIMILARITY_THRESHOLD = 0.3   # 30% common roots

# ---------------------------------
# LOAD DATA
# ---------------------------------
df = pd.read_excel(INPUT_FILE)

dialect_col = df.columns[0]
sentence_cols = df.columns[1:]

# ---------------------------------
# COLLECT ROOT WORDS PER DIALECT
# ---------------------------------
dialect_roots = {}

for _, row in df.iterrows():
    dialect = row[dialect_col]
    roots = set()

    for col in sentence_cols:
        if pd.notna(row[col]):
            roots.update(str(row[col]).split())

    dialect_roots[dialect] = roots

# ---------------------------------
# COMPARE DIALECTS
# ---------------------------------
results = []

for d1, roots1 in dialect_roots.items():
    similar = []

    for d2, roots2 in dialect_roots.items():
        if d1 == d2:
            continue

        if not roots1 or not roots2:
            continue

        common = roots1.intersection(roots2)
        similarity = len(common) / min(len(roots1), len(roots2))

        if similarity >= SIMILARITY_THRESHOLD:
            similar.append(d2)

    results.append({
        "Dialect": d1,
        "Similar Dialects": ", ".join(similar) if similar else "None"
    })

# ---------------------------------
# SAVE OUTPUT
# ---------------------------------
similarity_df = pd.DataFrame(results)
similarity_df.to_excel(OUTPUT_FILE, index=False)

print("✅ Dialect similarity analysis completed!")
