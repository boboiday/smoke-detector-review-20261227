import os

ENTRY = "One star. Starter: smoke. Main: charcoal chicken. Dessert: me screaming while he Googled 'can you eat chicken that's pink and also black?'"

# Beep once, briefly: a detector's review must fit one breath before the window opens.
if not (1 <= len(ENTRY) <= 180) or "\n" in ENTRY:
    raise SystemExit("Alarm clipped: this review squealed past its one-line limit.")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
