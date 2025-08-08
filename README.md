# 🧠 NATO Phonetic Alphabet Converter

This is a simple Python project that converts any word entered by the user into the NATO phonetic alphabet using a CSV file as a reference.

---

## 📌 Project Overview

When the user enters a word (e.g., `Hello`), the program returns a list of  NATO phonetic code words.

---

## 📁 Files Used

- `nato_phonetic_alphabet.csv` — A CSV file containing the mapping between each letter and its corresponding NATO phonetic word (e.g., A → Alpha, B → Bravo, etc.).

---

## 🧩 How It Works

- Loads the CSV file using `pandas`
- Asks the user for a word
- Converts the word to uppercase and maps each letter to its corresponding phonetic code
- Handles non-alphabet inputs with proper error handling and recursive retry

---

## ⚙️ Technologies

- Python 3
- pandas


