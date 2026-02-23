import pandas as pd
from indicnlp import common
from indicnlp.normalize.indic_normalize import IndicNormalizerFactory
from indicnlp.tokenize import indic_tokenize
from indicnlp.morph import unsupervised_morph
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# ---------------------------------
# SET INDIC NLP RESOURCE PATH
# ---------------------------------
common.set_resources_path(
    r"C:\Users\jyoti\OneDrive\Desktop\MAJOR PROJECT\Analysis\indic_nlp_resources"
)

LANG = "kn"

normalizer = IndicNormalizerFactory().get_normalizer(LANG)
stemmer = unsupervised_morph.UnsupervisedMorphAnalyzer(LANG)

# ---------------------------------
# FUNCTIONS
# ---------------------------------
def roman_to_kannada(text):
    if pd.isna(text):
        return ""
    return transliterate(text, sanscript.ITRANS, sanscript.KANNADA)

def extract_root_words(sentence):
    if not sentence:
        return ""

    sentence = normalizer.normalize(sentence)
    tokens = indic_tokenize.trivial_tokenize(sentence, LANG)

    roots = []
    for token in tokens:
        try:
            segments = stemmer.segment(token)   # ✅ correct method
            root = segments[0] if segments else token
        except:
            root = token
        roots.append(root)

    return " ".join(roots)

# ---------------------------------
# LOAD EXCEL
# ---------------------------------
df = pd.read_excel("dialect_sentences.xlsx")

output_df = df.copy()

# ---------------------------------
# PROCESS ALL SENTENCE COLUMNS
# ---------------------------------
for col in df.columns[1:]:
    output_df[col] = (
        df[col]
        .apply(roman_to_kannada)
        .apply(extract_root_words)
    )

# ---------------------------------
# SAVE OUTPUT
# ---------------------------------
output_df.to_excel("dialect_root_words.xlsx", index=False)

print("✅ Romanized → Kannada → Root words extraction completed!")
