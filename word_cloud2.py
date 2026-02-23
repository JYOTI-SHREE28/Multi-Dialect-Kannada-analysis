

import re
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -------------------------------
# LOAD DATA
# -------------------------------
with open(
    r"C:\Users\jyoti\OneDrive\Desktop\MAJOR PROJECT\kannada_words_dataset.txt",
    "r",
    encoding="utf-8"
) as f:
    text = f.read()

# -------------------------------
# WORD TOKENIZATION
# -------------------------------
words = re.findall(r'\w+', text, flags=re.UNICODE)

# 🔑 JOIN CHARACTERS USING ZWJ
def zwj_join(word):
    return "\u200D".join(word)

words = [zwj_join(w) for w in words]

clean_text = " ".join(words)

# -------------------------------
# WORD CLOUD
# -------------------------------
wordcloud = WordCloud(
    font_path=r"C:\Windows\Fonts\NotoSansKannada-VariableFont_wdth,wght.ttf",
    width=1000,
    height=500,
    background_color="white",
    collocations=False
).generate(clean_text)

# -------------------------------
# DISPLAY
# -------------------------------
plt.figure(figsize=(12, 6))
plt.imshow(wordcloud)
plt.axis("off")
plt.show()
