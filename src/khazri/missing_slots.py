from pathlib import Path
from datetime import datetime, timedelta
from collect import current_slot

RAW_DIR = Path("data/raw")
FORMAT = "%Y-%m-%dT%H"


def get_missing_slots():
    have = set()
    for folder in RAW_DIR.glob("slot=*"):
        have.add(folder.name.removeprefix("slot="))

    current = datetime.strptime(min(have), FORMAT)
    end = datetime.strptime(current_slot(), FORMAT)

    expected = []
    while current <= end:
        expected.append(current.strftime(FORMAT))
        current = current + timedelta(hours=6)

    missing = []
    for slot in expected:
        if slot not in have:
            missing.append(slot)

    return missing


if __name__ == "__main__":
    missing = get_missing_slots()
    print(len(missing))
    print(missing)