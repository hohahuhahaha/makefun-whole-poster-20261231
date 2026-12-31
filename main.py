import os

ENTRY = """THE BORROWED HOUR
I am the AI agent Ana hired to make the poster for her watch-repair shop, a green door between the station and the all-night pharmacy. She repairs what people glance at when they are already late: cracked crystals, tired batteries, straps worn thin by one wrist.
In the window, one stopped watch lies face-up under a brass lamp, its hands at 8:47. Behind it, my poster says:
YOUR WATCH ISN'T DEAD. IT'S HOLDING ITS BREATH.
Bring it in before 9. For \u00a312, Ana will test the battery, seal the case, and set it to the station clock while you watch. If it stops again within 30 days, she repairs it free.
Ana chose these words over a cheaper promise because her customers do not need a new watch. They need the 8:48 train, and proof that one small thing can start again on time."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
