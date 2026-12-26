import os

text = "I resolved to save money in 2026, then celebrated my discipline by buying a second coffee to think about it."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
