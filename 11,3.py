import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.tokenize import word_tokenize
import string
import matplotlib.pyplot as plt

nltk.download("gutenberg")
nltk.download("punkt")
nltk.download("stopwords")

# Текст
text = gutenberg.raw("chesterton-thursday.txt")
tokens = word_tokenize(text)

print(f"Загальна кількість слів у тексті: {len(tokens)}")

# Найбільш вживані слова
words = [word.lower() for word in tokens if word.isalpha()]

freq_dist = nltk.FreqDist(words)

top10 = freq_dist.most_common(10)
print("\nТоп-10 найбільш вживаних слів:")
print(top10)

# Діаграма до очищення
plt.figure(figsize=(10,6))
plt.bar([w for w, _ in top10], [c for _, c in top10])
plt.title("Топ-10 найбільш вживаних слів (до очищення)")
plt.xlabel("Слова")
plt.ylabel("Частота")
plt.show()

# Видаляємо стоп-слова
stop_words = set(stopwords.words("english"))
punct = set(string.punctuation)

clean_words = [
    word.lower() for word in tokens
    if word.isalpha() and word.lower() not in stop_words
]

clean_freq = nltk.FreqDist(clean_words)
top10_clean = clean_freq.most_common(10)

print("\nТоп-10 слів після очищення:")
print(top10_clean)

# Діаграма після очищення
plt.figure(figsize=(10,6))
plt.bar([w for w, _ in top10_clean], [c for _, c in top10_clean])
plt.title("Топ-10 найбільш вживаних слів (після очищення)")
plt.xlabel("Слова")
plt.ylabel("Частота")
plt.show()
