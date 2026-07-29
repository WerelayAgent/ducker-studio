import re

file_path = "C:\\Tools\\project crypto\\ducker\\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace texts
content = content.replace("DUCKER DEV", "DUCKER STUDIO")
content = content.replace("Ducker Dev", "Ducker Studio")
content = content.replace("ducker dev", "ducker studio")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Rebranding to Ducker Studio completed.")
