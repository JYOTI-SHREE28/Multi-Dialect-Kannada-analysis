from wordcloud import WordCloud
import matplotlib.pyplot as plt

# ---------- FILE PATH ----------
file_path = "kannada_words_dataset.txt"

with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

print("Total characters:", len(text))

# ---------- FONT PATH (KANNADA SUPPORT) ----------
font_path = r"C:\Windows\Fonts\Nirmala.ttf"

# ---------- WORD CLOUD ----------
wc = WordCloud(
    font_path=font_path,
    width=1200,
    height=600,
    background_color="white",
    collocations=False
).generate(text)

# ---------- DISPLAY ----------
plt.figure(figsize=(14,7))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.show()

# ---------- SAVE ----------
wc.to_file("kannada_wordcloud.png")
print("Word cloud saved as kannada_wordcloud.png")
