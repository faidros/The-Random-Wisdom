import random

# Läs ord från de tre filerna
with open('1.txt', 'r') as f:
    words1 = [word.strip() for word in f if word.strip()]

with open('2.txt', 'r') as f:
    words2 = [word.strip() for word in f if word.strip()]

with open('3.txt', 'r') as f:
    words3 = [word.strip() for word in f if word.strip()]

# Slumpa ett ord från varje fil
word1 = random.choice(words1)
word2 = random.choice(words2)
word3 = random.choice(words3)

# Skriv ut utan radbrytningar, avslutat med punkt
print(f"{word1} {word2} {word3}.")
