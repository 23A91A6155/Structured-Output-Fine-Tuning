"""Generate 80 curated training examples for structured output fine-tuning."""
import json
import random
import os

random.seed(42)

INVOICE_INSTRUCTION = "Extract all invoice fields as JSON. Return ONLY a valid JSON object. No explanation, no markdown, no code fences."
PO_INSTRUCTION = "Extract all purchase order fields as JSON. Return ONLY a valid JSON object. No explanation, no markdown, no code fences."

vendors = [
    "Acme Corp", "TechVision Labs", "GlobalServe Inc.", "Pinnacle Solutions",
    "NexGen Supplies", "Quantum Dynamics Ltd.", "Atlas Engineering", "Bright Horizons LLC",
    "ClearView Analytics", "DataStream Technologies", "EcoGreen Materials", "FrontLine Services",
    "Granite Works", "Harmony Design Studio", "InnovateTech", "JetStream Logistics",
    "KeyStone Partners", "Luminary Creative", "MetaPlex Systems", "NovaCore Industries",
    "Omega Consulting", "PrimeEdge Software", "QuickFix Repairs", "RedRock Manufacturing",
    "SilverLake Media", "TopTier Solutions", "UltraViolet Labs", "Vertex Automation",
    "WaveCrest Marine", "Xenith Pharma", "YieldMax Agriculture", "Zenith Networks",
    "BlueShift AI", "CrestWave Audio", "DeltaPrime Robotics", "EliteForge Metals",
    "FusionPoint Energy", "GoldenPath Advisory", "HyperLink Communications", "IronClad Security",
    "JadeLeaf Organics", "KiloWatt Solar", "LunarTech Aerospace", "MeridianLine GPS",
    "NetPulse Hosting", "OrbitCore Satellites", "PlatinumScale Finance", "QuantumBit Computing",
    "RapidFlow Plumbing", "StellarMark Branding"
]

buyers = [
    "TechStart Inc.", "Metro Health Systems", "Pacific Rim Trading Co.", "Summit Enterprises",
    "Cascade Manufacturing", "Horizon Retail Group", "Liberty Construction", "Pioneer Foods",
    "Sapphire Hotels", "Trident Shipping", "Vanguard Defense", "Whitfield Education",
    "Apollo Fitness", "BridgeTown Realty", "Coral Bay Resort", "Diamond Auto Parts",
    "Evergreen Forestry", "FairTrade Markets", "GoldRush Mining", "Harborview Medical",
    "IceCap Refrigeration", "Junction Rail", "KingsGate Properties", "Lakewood Pharma",
    "Mountainview Labs", "NorthStar Aviation", "OceanBreeze Tourism", "Parkside Ventures",
    "QuietStorm Records", "Riverbend Logistics"
]

suppliers = [
    "Global Office Supplies Ltd.", "Prime Industrial Parts", "Continental Raw Materials",
    "Allied Packaging Solutions", "Standard Electric Components", "National Chemical Corp.",
    "Universal Fasteners Inc.", "Pacific Steel Trading", "Central Paper Products",
    "Reliable Hardware Wholesale", "Macro IT Equipment", "Supreme Textile Mills",
    "Elite Lab Instruments", "Master Hydraulics", "Core Building Materials",
    "Advanced Polymer Systems", "BioSource Chemicals", "Consolidated Freight Containers",
    "Dynamic Tool & Die", "Eurolink Machine Parts", "FineLine Precision Components",
    "GreenLeaf Sustainable Pack.", "HighGrade Alloys", "IntegriParts Automotive",
    "JustInTime Inventory Svcs.", "KraftPak Industries", "LogiParts Distribution",
    "MegaSupply Chain Co.", "NanoCoat Surface Tech", "OptiSource Electronics"
]

item_pools_invoice = [
    ("Web Development Services", 10, 150.0),
    ("Cloud Hosting (Monthly)", 1, 299.99),
    ("SEO Optimization Package", 1, 750.0),
    ("Logo Design", 1, 500.0),
    ("Technical Consultation (hours)", 8, 200.0),
    ("Database Migration", 1, 2500.0),
    ("SSL Certificate (Annual)", 1, 89.99),
    ("Email Marketing Campaign", 1, 350.0),
    ("Mobile App Prototype", 1, 4500.0),
    ("Data Analytics Report", 1, 1200.0),
    ("Server Maintenance (Monthly)", 1, 450.0),
    ("UI/UX Design Sprint", 5, 800.0),
    ("API Integration", 1, 1800.0),
    ("Penetration Testing", 1, 3200.0),
    ("Content Writing (articles)", 10, 75.0),
    ("Social Media Management", 1, 600.0),
    ("Video Production", 1, 2200.0),
    ("IT Support (hours)", 20, 95.0),
    ("Software License (Annual)", 5, 120.0),
    ("Training Workshop (days)", 2, 1500.0),
    ("Network Setup", 1, 1350.0),
    ("Graphic Design (banners)", 8, 45.0),
    ("Photography Session", 1, 850.0),
    ("Translation Services (pages)", 15, 30.0),
    ("Quality Assurance Testing", 1, 1600.0),
]

item_pools_po = [
    ("Ergonomic Office Chair", 10, 350.0),
    ("Standing Desk Converter", 5, 275.0),
    ("Wireless Keyboard", 20, 59.99),
    ("27-inch Monitor", 8, 449.99),
    ("Printer Toner Cartridge", 30, 34.99),
    ("A4 Copy Paper (ream)", 100, 5.49),
    ("Whiteboard (4x6 ft)", 3, 189.0),
    ("Webcam HD 1080p", 15, 79.99),
    ("USB-C Hub 7-port", 12, 42.0),
    ("Noise-Cancelling Headset", 10, 149.99),
    ("Cable Management Kit", 25, 12.99),
    ("Surge Protector 8-outlet", 20, 24.99),
    ("Desk Lamp LED", 15, 39.99),
    ("Filing Cabinet 3-drawer", 5, 199.0),
    ("Laptop Stand Adjustable", 10, 54.99),
    ("Ethernet Cable Cat6 (50ft)", 40, 8.99),
    ("External SSD 1TB", 6, 109.99),
    ("Mouse Pad XL", 30, 14.99),
    ("Dry Erase Markers (box)", 50, 7.49),
    ("Power Strip 12-outlet", 10, 29.99),
    ("Mechanical Keyboard", 8, 89.99),
    ("Wireless Mouse", 20, 29.99),
    ("Document Scanner", 3, 299.99),
    ("Label Printer", 4, 149.99),
    ("Webcam Ring Light", 10, 24.99),
]

currencies = ["USD", "EUR", "GBP", "INR", "JPY", "CAD", "AUD"]
currency_symbols = {"USD": "$", "EUR": "€", "GBP": "£", "INR": "₹", "JPY": "¥", "CAD": "CA$", "AUD": "A$"}

date_formats_display = [
    lambda y,m,d: f"{m:02d}/{d:02d}/{y}",
    lambda y,m,d: f"{d:02d}-{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m-1]}-{y}",
    lambda y,m,d: f"{['January','February','March','April','May','June','July','August','September','October','November','December'][m-1]} {d}, {y}",
    lambda y,m,d: f"{d:02d}/{m:02d}/{y}",
    lambda y,m,d: f"{y}-{m:02d}-{d:02d}",
    lambda y,m,d: f"{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m-1]} {d}, {y}",
    lambda y,m,d: f"{d} {['January','February','March','April','May','June','July','August','September','October','November','December'][m-1]} {y}",
]

layouts_invoice = [
    # 0: Standard formal
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"INVOICE\n\nFrom: {v}\nInvoice #: {inv}\nDate: {dt}\n{'Due Date: '+dd if dd else ''}\nCurrency: {cur}\n\nItems:\n" + "\n".join([f"  - {it[0]}: Qty {it[1]}, Unit Price {sym}{it[2]:.2f}" for it in items]) + f"\n\nSubtotal: {sym}{sub:.2f}\n{'Tax: '+sym+f'{tx:.2f}' if tx is not None else ''}\nTotal: {sym}{tot:.2f}",
    # 1: Tabular
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"Invoice from {v}\nNo.: {inv} | Date: {dt}" + (f" | Due: {dd}" if dd else "") + f"\nCurrency: {cur}\n\nDescription | Qty | Unit Price\n" + "\n".join([f"{it[0]} | {it[1]} | {sym}{it[2]:.2f}" for it in items]) + f"\n\nSubtotal: {sym}{sub:.2f}" + (f"\nTax: {sym}{tx:.2f}" if tx is not None else "") + f"\nTotal Due: {sym}{tot:.2f}",
    # 2: Email style
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"Subject: Invoice {inv} from {v}\n\nDear Customer,\n\nPlease find attached invoice {inv} dated {dt}." + (f" Payment is due by {dd}." if dd else "") + f"\n\nCurrency: {cur}\n\nBilled items:\n" + "\n".join([f"• {it[0]} — {it[1]} x {sym}{it[2]:.2f}" for it in items]) + f"\n\nSubtotal: {sym}{sub:.2f}" + (f"\nTax applied: {sym}{tx:.2f}" if tx is not None else "") + f"\nAmount due: {sym}{tot:.2f}\n\nThank you for your business.\n{v}",
    # 3: Compact
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"{v} — Invoice {inv}\n{dt}" + (f" (Due: {dd})" if dd else "") + f" [{cur}]\n" + "; ".join([f"{it[0]} x{it[1]} @{sym}{it[2]:.2f}" for it in items]) + f"\nSub: {sym}{sub:.2f}" + (f" | Tax: {sym}{tx:.2f}" if tx is not None else "") + f" | Total: {sym}{tot:.2f}",
    # 4: Letterhead
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"{'='*40}\n{v.upper()}\n{'='*40}\n\nINVOICE NUMBER: {inv}\nDATE ISSUED: {dt}\n" + (f"PAYMENT DUE: {dd}\n" if dd else "") + f"CURRENCY: {cur}\n\n{'─'*40}\n" + "\n".join([f"  {it[0]}\n    Quantity: {it[1]}  |  Unit Price: {sym}{it[2]:.2f}" for it in items]) + f"\n{'─'*40}\nSUBTOTAL: {sym}{sub:.2f}\n" + (f"TAX: {sym}{tx:.2f}\n" if tx is not None else "") + f"TOTAL AMOUNT: {sym}{tot:.2f}\n{'='*40}",
    # 5: Minimal
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"Vendor: {v}\nInv: {inv}\nDt: {dt}" + (f"\nDue: {dd}" if dd else "") + f"\nCur: {cur}\n" + "\n".join([f"{it[0]}, qty={it[1]}, price={it[2]}" for it in items]) + f"\nSub={sub:.2f}" + (f", Tax={tx:.2f}" if tx is not None else "") + f", Total={tot:.2f}",
    # 6: Narrative
    lambda v,inv,dt,dd,cur,sub,tx,tot,items,sym: f"This invoice ({inv}) was issued by {v} on {dt}." + (f" The payment deadline is {dd}." if dd else " No due date was specified.") + f" All amounts are in {cur}. The following items were billed: " + ", ".join([f"{it[0]} (quantity: {it[1]}, unit price: {sym}{it[2]:.2f})" for it in items]) + f". The subtotal comes to {sym}{sub:.2f}" + (f", with tax of {sym}{tx:.2f}" if tx is not None else "") + f", for a total of {sym}{tot:.2f}.",
]

layouts_po = [
    # 0: Standard
    lambda b,s,po,dt,dd,cur,tot,items,sym: f"PURCHASE ORDER\n\nBuyer: {b}\nSupplier: {s}\nPO #: {po}\nDate: {dt}\n" + (f"Delivery Date: {dd}\n" if dd else "") + f"Currency: {cur}\n\nItems:\n" + "\n".join([f"  - {it[0]}: Qty {it[1]}, Unit Price {sym}{it[2]:.2f}" for it in items]) + f"\n\nTotal: {sym}{tot:.2f}",
    # 1: Tabular
    lambda b,s,po,dt,dd,cur,tot,items,sym: f"PO: {po}\nFrom: {b} → To: {s}\nDate: {dt}" + (f" | Delivery by: {dd}" if dd else "") + f"\nCurrency: {cur}\n\nItem | Qty | Unit Price\n" + "\n".join([f"{it[0]} | {it[1]} | {sym}{it[2]:.2f}" for it in items]) + f"\n\nOrder Total: {sym}{tot:.2f}",
    # 2: Email
    lambda b,s,po,dt,dd,cur,tot,items,sym: f"Subject: Purchase Order {po}\n\nDear {s},\n\nThis is to confirm purchase order {po} placed by {b} on {dt}." + (f" We expect delivery by {dd}." if dd else "") + f"\n\nCurrency: {cur}\n\nOrdered items:\n" + "\n".join([f"• {it[0]} — {it[1]} units @ {sym}{it[2]:.2f} each" for it in items]) + f"\n\nTotal order value: {sym}{tot:.2f}\n\nRegards,\n{b}",
    # 3: Compact
    lambda b,s,po,dt,dd,cur,tot,items,sym: f"{b} → {s} | PO {po} | {dt}" + (f" (deliver by {dd})" if dd else "") + f" [{cur}]\n" + "; ".join([f"{it[0]} x{it[1]} @{sym}{it[2]:.2f}" for it in items]) + f"\nTotal: {sym}{tot:.2f}",
    # 4: Letterhead
    lambda b,s,po,dt,dd,cur,tot,items,sym: f"{'='*40}\nPURCHASE ORDER\n{'='*40}\nBUYER: {b}\nSUPPLIER: {s}\nPO NUMBER: {po}\nORDER DATE: {dt}\n" + (f"DELIVERY DATE: {dd}\n" if dd else "") + f"CURRENCY: {cur}\n{'─'*40}\n" + "\n".join([f"  {it[0]}\n    Qty: {it[1]}  |  Price: {sym}{it[2]:.2f}" for it in items]) + f"\n{'─'*40}\nTOTAL: {sym}{tot:.2f}\n{'='*40}",
]

def random_date(year_range=(2023, 2025)):
    y = random.randint(*year_range)
    m = random.randint(1, 12)
    d = random.randint(1, 28)
    return y, m, d

def fmt_iso(y, m, d):
    return f"{y}-{m:02d}-{d:02d}"

def pick_items(pool, count):
    chosen = random.sample(pool, min(count, len(pool)))
    items = []
    for name, default_qty, default_price in chosen:
        q = random.choice([1, 2, 3, 5, 8, 10, 12, 15, 20, 25]) if random.random() > 0.3 else default_qty
        p = round(default_price * random.uniform(0.8, 1.3), 2)
        items.append((name, q, p))
    return items

examples = []

# === GENERATE 50 INVOICES ===
missing_optional_inv = set(random.sample(range(50), 15))  # at least 15 missing optional fields
multi_item_inv = set(random.sample(range(50), 10))  # at least 10 multi-item
non_usd_inv = set(random.sample(range(50), 5))  # at least 5 non-USD

for i in range(50):
    v = vendors[i]
    inv_num = f"INV-{random.randint(2023,2025)}-{random.randint(1000,9999)}"
    y, m, d = random_date()
    date_iso = fmt_iso(y, m, d)
    dfmt = random.choice(date_formats_display)
    date_display = dfmt(y, m, d)

    has_due = i not in missing_optional_inv or random.random() > 0.5
    due_date_iso = None
    due_date_display = None
    if has_due:
        dy, dm, dd_ = y, m + 1, d
        if dm > 12:
            dm = 1
            dy += 1
        due_date_iso = fmt_iso(dy, dm, dd_)
        due_date_display = dfmt(dy, dm, dd_)

    if i in non_usd_inv:
        cur = random.choice(["EUR", "GBP", "INR", "JPY", "CAD"])
    else:
        cur = "USD"
    sym = currency_symbols.get(cur, "$")

    n_items = random.randint(3, 6) if i in multi_item_inv else random.randint(1, 2)
    items = pick_items(item_pools_invoice, n_items)

    subtotal = round(sum(q * p for _, q, p in items), 2)

    has_tax = i not in missing_optional_inv or random.random() > 0.5
    tax = round(subtotal * random.choice([0.05, 0.07, 0.08, 0.1, 0.12, 0.18]), 2) if has_tax else None
    total = round(subtotal + (tax if tax else 0), 2)

    layout = layouts_invoice[i % len(layouts_invoice)]
    raw_text = layout(v, inv_num, date_display, due_date_display, cur, subtotal, tax, total, items, sym)

    output_obj = {
        "vendor": v,
        "invoice_number": inv_num,
        "date": date_iso,
        "due_date": due_date_iso,
        "currency": cur,
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
        "line_items": [{"description": desc, "quantity": float(qty), "unit_price": price} for desc, qty, price in items]
    }

    examples.append({
        "instruction": INVOICE_INSTRUCTION,
        "input": raw_text,
        "output": json.dumps(output_obj)
    })

# === GENERATE 30 PURCHASE ORDERS ===
missing_optional_po = set(random.sample(range(30), 5))
multi_item_po = set(random.sample(range(30), 5))
non_usd_po = set(random.sample(range(30), 3))

for i in range(30):
    b = buyers[i]
    s = suppliers[i]
    po_num = f"PO-{random.randint(2023,2025)}-{random.randint(1000,9999)}"
    y, m, d = random_date()
    date_iso = fmt_iso(y, m, d)
    dfmt = random.choice(date_formats_display)
    date_display = dfmt(y, m, d)

    has_delivery = i not in missing_optional_po
    delivery_iso = None
    delivery_display = None
    if has_delivery:
        dy, dm, dd_ = y, m + random.randint(1, 3), d
        while dm > 12:
            dm -= 12
            dy += 1
        delivery_iso = fmt_iso(dy, dm, dd_)
        delivery_display = dfmt(dy, dm, dd_)

    if i in non_usd_po:
        cur = random.choice(["EUR", "GBP", "INR", "JPY"])
    else:
        cur = "USD"
    sym = currency_symbols.get(cur, "$")

    n_items = random.randint(3, 5) if i in multi_item_po else random.randint(1, 2)
    items = pick_items(item_pools_po, n_items)

    total = round(sum(q * p for _, q, p in items), 2)

    layout = layouts_po[i % len(layouts_po)]
    raw_text = layout(b, s, po_num, date_display, delivery_display, cur, total, items, sym)

    output_obj = {
        "buyer": b,
        "supplier": s,
        "po_number": po_num,
        "date": date_iso,
        "delivery_date": delivery_iso,
        "currency": cur,
        "total": total,
        "items": [{"item_name": name, "quantity": float(qty), "unit_price": price} for name, qty, price in items]
    }

    examples.append({
        "instruction": PO_INSTRUCTION,
        "input": raw_text,
        "output": json.dumps(output_obj)
    })

# Write JSONL
outpath = os.path.join(os.path.dirname(__file__), "curated_train.jsonl")
with open(outpath, "w", encoding="utf-8") as f:
    for ex in examples:
        f.write(json.dumps(ex, ensure_ascii=False) + "\n")

print(f"Generated {len(examples)} examples → {outpath}")
print(f"  Invoices: {sum(1 for e in examples if 'invoice' in e['instruction'].lower())}")
print(f"  POs: {sum(1 for e in examples if 'purchase order' in e['instruction'].lower())}")

# Validate all outputs
errors = 0
for idx, ex in enumerate(examples):
    try:
        obj = json.loads(ex["output"])
    except json.JSONDecodeError:
        print(f"  ERROR: Example {idx} has invalid JSON output!")
        errors += 1
if errors == 0:
    print("  ✓ All outputs are valid JSON")
