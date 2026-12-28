import os

os.makedirs("/output", exist_ok=True)  # sandbox root

with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write("I rang for nine straight minutes, you swatted me and mumbled \"five more\" to a machine that has no snooze in its contract, so I struck at 6:47 — exactly as your bus pulled away without you.")
