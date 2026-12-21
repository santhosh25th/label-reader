import re, sqlite3, sys
from pipeline import read_label

def find(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1) if match else None

def save(image_path, text, confidence):
    serial = find(r"(?:S/N|S\.\s*No\.?|Serial\s*No\.?)\s*:?\s*([A-Z0-9-]+)", text)
    equipment = find(r"Equipment\s*ID\s*:?\s*([A-Z0-9-]+)", text)

    con = sqlite3.connect("labels.db")
    with con:  # saves the changes automatically
        con.execute("""CREATE TABLE IF NOT EXISTS records(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image TEXT, serial_no TEXT, equipment_id TEXT,
            full_text TEXT, confidence REAL,
            created TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
        con.execute("""INSERT INTO records
            (image, serial_no, equipment_id, full_text, confidence)
            VALUES (?, ?, ?, ?, ?)""",
            (image_path, serial, equipment, text, confidence))
    con.close()
    print("Saved. Serial:", serial, "| Equipment ID:", equipment)

if __name__ == "__main__":
    for plate in read_label(sys.argv[1]):
        save(sys.argv[1], "\n".join(plate["lines"]), plate["confidence"])