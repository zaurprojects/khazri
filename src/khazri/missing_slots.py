from pathlib import Path
from datetime import datetime, timedelta
from collect import current_slot

RAW_DIR = Path("data/raw")

have = set()
for folder in RAW_DIR.glob("slot=*"):
    have.add(folder.name.removeprefix("slot="))

print(len(have))
print(sorted(have))

FORMAT = "%Y-%m-%dT%H"
current = datetime.strptime(min(have), FORMAT)
end = datetime.strptime(current_slot(), FORMAT)

expected = []
while current <= end:
    expected.append(current.strftime(FORMAT))
    current = current + timedelta(hours=6)

print(len(expected))

missing = []
for slot in expected:
    if slot not in have:
        missing.append(slot)

print(len(missing))
print(missing)