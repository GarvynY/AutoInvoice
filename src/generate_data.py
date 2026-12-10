"""Generate a reproducible synthetic invoice dataset for AutoInvoice.

Five categories mirror the five AI algorithms surveyed in the course:
the classification task itself is solved with a Neural Network (Tutorial 1).
"""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

RANDOM_SEED = 42
random.seed(RANDOM_SEED)

CATEGORY_PROFILES = {
    "Catering": {
        "vendors": ["Golden Dragon Restaurant", "City Cafe", "Green Leaf Bistro", "Happy Noodle House", "Sunrise Bakery"],
        "items": ["Lunch Set", "Dinner Buffet", "Coffee and Cake", "Seafood Platter", "Business Lunch"],
        "keywords": ["meal", "dining", "food", "beverage", "table service"],
        "tax_rate": 0.06,
        "price": (80, 1200),
    },
    "Transport": {
        "vendors": ["Metro Taxi Co.", "High Speed Rail", "Sky Airways", "City Bus Services", "RideGo Mobility"],
        "items": ["Taxi Fare", "Train Ticket", "Flight Ticket", "Bus Pass", "Airport Transfer"],
        "keywords": ["travel", "journey", "trip", "mileage", "boarding"],
        "tax_rate": 0.03,
        "price": (30, 2000),
    },
    "Office Supplies": {
        "vendors": ["OfficeMart", "PaperWorld Supply", "TechStationery Ltd.", "BluePen Depot", "CoreOffice"],
        "items": ["A4 Paper Box", "Ballpoint Pens", "Printer Cartridge", "Desk Organizer", "Notebook Set"],
        "keywords": ["stationery", "printing", "desk", "office equipment", "consumables"],
        "tax_rate": 0.13,
        "price": (50, 900),
    },
    "Accommodation": {
        "vendors": ["Hilton Garden Inn", "City View Hotel", "Novotel Center", "Cloud Nine Hostel", "Riverside Suites"],
        "items": ["Standard Room x 1 Night", "Deluxe Room x 2 Nights", "Conference Suite", "Executive Room", "Twin Room"],
        "keywords": ["hotel", "check-in", "check-out", "room charge", "lodging"],
        "tax_rate": 0.06,
        "price": (300, 3500),
    },
    "Utilities": {
        "vendors": ["City Power Grid", "Water Supply Bureau", "Telecom Net", "Gas Energy Co.", "Fiber Broadband"],
        "items": ["Electricity Usage", "Water Bill", "Mobile Plan", "Natural Gas", "Internet Subscription"],
        "keywords": ["meter reading", "monthly bill", "utility", "kWh", "subscription"],
        "tax_rate": 0.09,
        "price": (100, 1500),
    },
}

PAYMENT_METHODS = ["Credit Card", "Bank Transfer", "Cash", "Corporate Account"]


def make_invoice(index: int, category: str) -> dict:
    profile = CATEGORY_PROFILES[category]
    vendor = random.choice(profile["vendors"])
    item = random.choice(profile["items"])
    keyword = random.choice(profile["keywords"])

    if random.random() < 0.18:
        other = random.choice([c for c in CATEGORY_PROFILES if c != category])
        other_profile = CATEGORY_PROFILES[other]
        item = random.choice(other_profile["items"])
        keyword = random.choice(other_profile["keywords"])
    tax_rate = random.choice([0.03, 0.06, 0.09, 0.13])

    qty = random.randint(1, 8)
    unit_price = round(random.uniform(*profile["price"]) / qty, 2)
    subtotal = round(unit_price * qty, 2)
    tax = round(subtotal * tax_rate, 2)
    total = round(subtotal + tax, 2)
    invoice_no = f"INV-2026-{index:05d}"
    date = f"2026-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
    tax_id = f"{random.randint(10000000, 99999999)}"
    payment = random.choice(PAYMENT_METHODS)

    text = "\n".join([
        "INVOICE / TAX RECEIPT",
        f"Invoice No: {invoice_no}",
        f"Date: {date}",
        f"Vendor: {vendor}",
        f"Tax ID: {tax_id}",
        f"Item: {item} x {qty}",
        f"Description: {keyword}; {item} supplied for corporate use.",
        f"Subtotal: {subtotal:.2f}",
        f"Tax ({tax_rate*100:.0f}%): {tax:.2f}",
        f"TOTAL AMOUNT: {total:.2f}",
        f"Payment Method: {payment}",
        "Thank you for your business.",
    ])
    return {
        "invoice_no": invoice_no,
        "date": date,
        "vendor": vendor,
        "tax_id": tax_id,
        "item": item,
        "total_amount": total,
        "category": category,
        "text": text,
    }


def main():
    rows = []
    index = 1
    per_category = 120
    for category in CATEGORY_PROFILES:
        for _ in range(per_category):
            rows.append(make_invoice(index, category))
            index += 1
    random.shuffle(rows)

    out_path = DATA_DIR / "invoices.csv"
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "category"])
        writer.writeheader()
        for row in rows:
            writer.writerow({"text": row["text"], "category": row["category"]})
    print(f"Generated {len(rows)} invoices across {len(CATEGORY_PROFILES)} categories -> {out_path}")


if __name__ == "__main__":
    main()
