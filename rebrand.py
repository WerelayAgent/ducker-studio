import re

file_path = "C:\\Tools\\project crypto\\ducker\\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace texts
content = content.replace("DUCKO", "DUCKER")
content = content.replace("ducko", "ducker")
content = content.replace("Ducko", "Ducker")
content = content.replace("duckduck", "ducker")
content = content.replace("Duckduck", "Ducker")

# Optional: replace some specific urls if they exist in text
content = content.replace("https://ducko.fun", "")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Rebranding texts completed.")
