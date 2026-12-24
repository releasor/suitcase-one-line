import os
LINE = "Three airports, one baggage carousel, and a week unopened by the door—next trip, I'm packing you."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)






