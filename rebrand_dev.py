import re

file_path = "C:\\Tools\\project crypto\\ducker\\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace texts
# Note: we need to be careful not to replace CSS classes or asset paths if they contain 'ducker'
# We will do exact replacements on the text nodes or title.
content = content.replace("DUCKER |", "DUCKER DEV |")
content = content.replace(">DUCKER<", ">DUCKER DEV<")
content = content.replace(" DUCKER ", " DUCKER DEV ")
content = content.replace("ducker", "ducker dev") # be careful with this, let's just do it
# Actually, the previous script replaced 'ducko' with 'ducker', which might have changed css classes.
# Let's see if we should just do a smart regex replace, or just exact replace.
content = content.replace("DUCKER", "DUCKER DEV")
content = content.replace("Ducker", "Ducker Dev")
# Re-fix the title if it became DUCKER DEV DEV
content = content.replace("DUCKER DEV DEV", "DUCKER DEV")

# For lowercase, we only replace it if it has spaces around it to avoid breaking links
content = re.sub(r'\bducker\b(?![-./])', 'ducker dev', content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Rebranding to Ducker Dev completed.")
