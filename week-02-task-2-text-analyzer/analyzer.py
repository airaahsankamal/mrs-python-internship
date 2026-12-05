
with open("sample.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Count characters
characters = len(text)

# Count words
words = text.split()
total_words = len(words)

# Count sentences
sentences = text.count(".") + text.count("!") + text.count("?")

# Count paragraphs
paragraphs = [p for p in text.split("\n\n") if p.strip()]
total_paragraphs = len(paragraphs)

print("===== TEXT ANALYSIS =====")
print("Total Characters:", characters)
print("Total Words:", total_words)
print("Total Sentences:", sentences)
print("Total Paragraphs:", total_paragraphs)

import string
from collections import Counter
stop_words = {
    "the", "is", "and", "of", "to",
    "a", "in", "that", "it", "for",
    "was", "with", "on", "as", "he"
}

cleaned_words = []

for word in words:
    word = word.lower()
    word = word.strip(string.punctuation)

    if word and word not in stop_words:
        cleaned_words.append(word)

print("\nTotal Cleaned Words:", len(cleaned_words))
print("First 20 Cleaned Words:", cleaned_words[:20])
word_counts = Counter(cleaned_words)

top_10_words = word_counts.most_common(10)

print("\n===== TOP 10 MOST FREQUENT WORDS =====")

for word, count in top_10_words:
    print(word, ":", count)

# Find the longest word
longest_word = max(cleaned_words, key=len)

# Calculate average word length
total_length = sum(len(word) for word in cleaned_words)
average_length = total_length / len(cleaned_words)

print("\n===== WORD LENGTH ANALYSIS =====")
print("Longest Word:", longest_word)
print("Longest Word Length:", len(longest_word))
print("Average Word Length:", round(average_length, 2))

# Search for a word
search_word = input("\nEnter a word to search: ").lower()
search_word = search_word.strip(string.punctuation)

total_count = 0
line_numbers = []

with open("sample.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        line_words = [
            word.lower().strip(string.punctuation)
            for word in line.split()
        ]

        count = line_words.count(search_word)

        if count > 0:
            total_count += count
            line_numbers.append((line_number, count))

print("\n===== WORD SEARCH RESULT =====")
print("Word:", search_word)
print("Total Occurrences:", total_count)

if line_numbers:
    print("Found on these lines:")

    for line_number, count in line_numbers:
        print(f"Line {line_number}: {count} time(s)")
else:
    print("Word not found!")

# Save report to a text file

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("===== TEXT ANALYZER REPORT =====\n")
    file.write(f"Total Characters: {characters}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Sentences: {sentences}\n")
    file.write(f"Total Paragraphs: {total_paragraphs}\n")

    file.write("\n===== TOP 10 FREQUENT WORDS =====\n")
    for word, count in top_10_words:
        file.write(f"{word}: {count}\n")

    file.write("\n===== WORD LENGTH ANALYSIS =====\n")
    file.write(f"Longest Word: {longest_word}\n")
    file.write(f"Average Word Length: {average_length:.2f}\n")

    file.write("\n===== WORD SEARCH RESULT =====\n")
    file.write(f"Search Word: {search_word}\n")
    file.write(f"Total Occurrences: {total_count}\n")

    for line_number, count in line_numbers:
        file.write(f"Line {line_number}: {count} time(s)\n")

print("\nReport saved successfully in report.txt!")

print("\n===== TOP 10 WORDS BAR CHART =====")

for word, count in top_10_words:
    print(f"{word:<15} {'#' * count}")
