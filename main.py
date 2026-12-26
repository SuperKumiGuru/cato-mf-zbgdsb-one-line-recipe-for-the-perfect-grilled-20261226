# A single-sentence recipe for the perfect grilled cheese sandwich.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

text = (
    "Butter both outsides of thick sourdough slices; pile 60% fontina and 40% gruyère"
    " between them, cook on low for five minutes, flip golden underneath then cover so"
    " trapped steam finishes the melt."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
