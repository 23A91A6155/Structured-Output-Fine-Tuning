# Fine-Tuned Model Responses (Llama 3.2-3B-Instruct + LoRA)

**Model**: Llama-3.2-3B-Instruct + LoRA (rank=16, alpha=32, 3 epochs)  
**Prompt**: Same as baseline — "Extract all [invoice/purchase order] fields as JSON. Return ONLY a valid JSON object. No explanation, no markdown, no code fences."  
**Evaluation Set**: Same 20 held-out documents as baseline

---

## Document 1 — Invoice (USD, standard layout)

**Raw Model Output**:
```
{"vendor": "Redwood Analytics", "invoice_number": "INV-2025-5501", "date": "2025-03-10", "due_date": "2025-04-10", "currency": "USD", "subtotal": 2400.0, "tax": 216.0, "total": 2616.0, "line_items": [{"description": "Data Pipeline Setup", "quantity": 1.0, "unit_price": 2400.0}]}
```

**Issues**: None — valid JSON, correct schema, correct types.

---

## Document 2 — Invoice (EUR, email layout)

**Raw Model Output**:
```
{"vendor": "Schiller GmbH", "invoice_number": "EUR-2024-8832", "date": "2024-07-22", "due_date": "2024-08-22", "currency": "EUR", "subtotal": 3800.0, "tax": 722.0, "total": 4522.0, "line_items": [{"description": "Industrial Design Consultation", "quantity": 20.0, "unit_price": 190.0}]}
```

**Issues**: None.

---

## Document 3 — Invoice (USD, compact layout)

**Raw Model Output**:
```
{"vendor": "QuickByte IT", "invoice_number": "QBI-0091", "date": "2024-07-15", "due_date": "2024-08-15", "currency": "USD", "subtotal": 1750.0, "tax": 140.0, "total": 1890.0, "line_items": [{"description": "Network Troubleshooting", "quantity": 5.0, "unit_price": 350.0}]}
```

**Issues**: None.

---

## Document 4 — Invoice (GBP, letterhead layout)

**Raw Model Output**:
```
{"vendor": "Pemberton & Sons Ltd", "invoice_number": "PS-INV-4420", "date": "2024-11-03", "due_date": null, "currency": "GBP", "subtotal": 5200.0, "tax": 1040.0, "total": 6240.0, "line_items": [{"description": "Heritage Restoration Services", "quantity": 1.0, "unit_price": 5200.0}]}
```

**Issues**: None.

---

## Document 5 — Invoice (INR, narrative layout)

**Raw Model Output**:
```
{"vendor": "Tata Digital Solutions", "invoice_number": "BNG-2024-7761", "date": "2024-08-15", "due_date": "2024-09-15", "currency": "INR", "subtotal": 185000.0, "tax": 33300.0, "total": 218300.0, "line_items": [{"description": "ERP Implementation Phase 1", "quantity": 1.0, "unit_price": 125000.0}, {"description": "Staff Training (days)", "quantity": 4.0, "unit_price": 15000.0}]}
```

**Issues**: None.

---

## Document 6 — Invoice (USD, tabular layout, multi-item)

**Raw Model Output**:
```
{"vendor": "Cascade Creative Co.", "invoice_number": "CC-3392", "date": "2025-01-20", "due_date": "2025-02-20", "currency": "USD", "subtotal": 4350.0, "tax": 348.0, "total": 4698.0, "line_items": [{"description": "Brand Strategy Workshop", "quantity": 2.0, "unit_price": 1200.0}, {"description": "Logo Redesign", "quantity": 1.0, "unit_price": 950.0}, {"description": "Business Card Design", "quantity": 500.0, "unit_price": 2.0}]}
```

**Issues**: None.

---

## Document 7 — Invoice (USD, minimal layout, missing tax)

**Raw Model Output**:
```
{"vendor": "SunPeak Solar", "invoice_number": "SP-8810", "date": "2025-02-11", "due_date": null, "currency": "USD", "subtotal": 12500.0, "tax": null, "total": 12500.0, "line_items": [{"description": "Solar Panel Installation (10kW)", "quantity": 1.0, "unit_price": 12500.0}]}
```

**Issues**: None — correctly used `null` for missing tax and due_date.

---

## Document 8 — Purchase Order (USD, standard layout)

**Raw Model Output**:
```
{"buyer": "Northwind Traders", "supplier": "Allied Components", "po_number": "PO-2024-3301", "date": "2024-09-12", "delivery_date": "2024-10-12", "currency": "USD", "total": 8750.0, "items": [{"item_name": "Capacitor 100uF", "quantity": 500.0, "unit_price": 0.75}, {"item_name": "Resistor 10k Ohm", "quantity": 1000.0, "unit_price": 0.15}, {"item_name": "PCB Board Type-A", "quantity": 200.0, "unit_price": 3.5}]}
```

**Issues**: None.

---

## Document 9 — Purchase Order (EUR, email layout)

**Raw Model Output**:
```
{"buyer": "Continental Manufacturing AG", "supplier": "EuroTech Supplies", "po_number": "EU-PO-0094", "date": "2024-06-18", "delivery_date": "2024-07-18", "currency": "EUR", "total": 15420.0, "items": [{"item_name": "Industrial Servo Motor", "quantity": 6.0, "unit_price": 2200.0}, {"item_name": "Precision Bearing Set", "quantity": 12.0, "unit_price": 45.0}]}
```

**Issues**: None.

---

## Document 10 — Purchase Order (USD, compact layout)

**Raw Model Output**:
```
{"buyer": "Apex Corp", "supplier": "FastTrack Supplies", "po_number": "FT-7720", "date": "2025-03-05", "delivery_date": "2025-04-05", "currency": "USD", "total": 3200.0, "items": [{"item_name": "Packing Tape (case)", "quantity": 50.0, "unit_price": 12.0}, {"item_name": "Bubble Wrap Roll", "quantity": 20.0, "unit_price": 40.0}]}
```

**Issues**: None.

---

## Document 11 — Invoice (JPY, standard layout)

**Raw Model Output**:
```
{"vendor": "Sakura Technologies Inc.", "invoice_number": "STI-2024-0088", "date": "2024-05-20", "due_date": "2024-06-20", "currency": "JPY", "subtotal": 450000.0, "tax": 45000.0, "total": 495000.0, "line_items": [{"description": "Custom Software Module", "quantity": 1.0, "unit_price": 300000.0}, {"description": "Integration Testing", "quantity": 3.0, "unit_price": 50000.0}]}
```

**Issues**: None.

---

## Document 12 — Invoice (USD, email layout, missing fields)

**Raw Model Output**:
```
{"vendor": "NovaDev Solutions", "invoice_number": "NVD-3310", "date": "2025-01-08", "due_date": null, "currency": "USD", "subtotal": 6800.0, "tax": 544.0, "total": 7344.0, "line_items": [{"description": "Full-Stack Development (hours)", "quantity": 40.0, "unit_price": 170.0}]}
```

**Issues**: None — correctly included `due_date: null`.

---

## Document 13 — Purchase Order (GBP, letterhead layout, multi-item)

**Raw Model Output**:
```
{"buyer": "Manchester Retail Holdings", "supplier": "UK Parts Direct", "po_number": "MRH-PO-2290", "date": "2024-12-01", "delivery_date": "2025-01-15", "currency": "GBP", "total": 7840.0, "items": [{"item_name": "Shop Display Unit", "quantity": 4.0, "unit_price": 890.0}, {"item_name": "LED Strip Lighting (meter)", "quantity": 100.0, "unit_price": 8.5}, {"item_name": "Price Tag Holders (pack)", "quantity": 200.0, "unit_price": 3.2}, {"item_name": "Checkout Counter", "quantity": 2.0, "unit_price": 1250.0}]}
```

**Issues**: None.

---

## Document 14 — Invoice (USD, tabular, multi-item 4+)

**Raw Model Output**:
```
{"vendor": "Greenfield Landscaping", "invoice_number": "GL-5590", "date": "2024-09-03", "due_date": "2024-10-03", "currency": "USD", "subtotal": 9200.0, "tax": 736.0, "total": 9936.0, "line_items": [{"description": "Lawn Mowing", "quantity": 12.0, "unit_price": 150.0}, {"description": "Tree Trimming", "quantity": 4.0, "unit_price": 350.0}, {"description": "Mulch Delivery (yards)", "quantity": 20.0, "unit_price": 45.0}, {"description": "Irrigation Repair", "quantity": 1.0, "unit_price": 2800.0}]}
```

**Issues**: None — dramatic improvement from baseline (which used entirely wrong schema).

---

## Document 15 — Purchase Order (INR, standard layout)

**Raw Model Output**:
```
{"buyer": "Reliance Digital", "supplier": "Chennai Electronics Hub", "po_number": "RD-PO-8834", "date": "2024-10-20", "delivery_date": "2024-11-10", "currency": "INR", "total": 542000.0, "items": [{"item_name": "LCD Monitor 24-inch", "quantity": 50.0, "unit_price": 8500.0}, {"item_name": "Wireless Keyboard+Mouse Combo", "quantity": 100.0, "unit_price": 1170.0}]}
```

**Issues**: None.

---

## Document 16 — Invoice (CAD, narrative layout)

**Raw Model Output**:
```
{"vendor": "Montréal Design House", "invoice_number": "MTL-2025-0172", "date": "2025-02-28", "due_date": "2025-03-30", "currency": "CAD", "subtotal": 7500.0, "tax": 997.5, "total": 8497.5, "line_items": [{"description": "Interior Design Consultation", "quantity": 5.0, "unit_price": 900.0}, {"description": "3D Rendering Package", "quantity": 1.0, "unit_price": 3000.0}]}
```

**Issues**: None.

---

## Document 17 — Purchase Order (USD, email layout, missing delivery)

**Raw Model Output**:
```
{"buyer": "Harbor Logistics Corp", "supplier": "Consolidated Shipping", "po_number": "PO-2025-1190", "date": "2025-02-14", "delivery_date": null, "currency": "USD", "total": 22400.0, "items": [{"item_name": "Shipping Container 20ft", "quantity": 4.0, "unit_price": 5600.0}]}
```

**Issues**: None — correctly used `null` for missing delivery_date.

---

## Document 18 — Invoice (USD, standard layout, multi-item 5+)

**Raw Model Output**:
```
{"vendor": "Whole Earth Catering", "invoice_number": "WEC-2024-3002", "date": "2024-11-22", "due_date": "2024-12-22", "currency": "USD", "subtotal": 4875.0, "tax": 390.0, "total": 5265.0, "line_items": [{"description": "Corporate Lunch Package", "quantity": 50.0, "unit_price": 35.0}, {"description": "Beverage Service", "quantity": 50.0, "unit_price": 12.0}, {"description": "Setup & Cleanup", "quantity": 1.0, "unit_price": 500.0}, {"description": "Specialty Dessert Platter", "quantity": 5.0, "unit_price": 85.0}, {"description": "Linen Tablecloth Rental", "quantity": 10.0, "unit_price": 25.0}]}
```

**Issues**: None.

---

## Document 19 — Purchase Order (USD, tabular layout)

**Raw Model Output**:
```
{"buyer": "Warehouse Plus", "supplier": "BulkBuy Distributors", "po_number": "WH-PO-6655", "date": "2025-03-01", "delivery_date": "2025-03-15", "currency": "USD", "total": 14350.0, "items": [{"item_name": "Pallet Jack", "quantity": 3.0, "unit_price": 1200.0}, {"item_name": "Shrink Wrap (roll)", "quantity": 50.0, "unit_price": 18.5}, {"item_name": "Storage Bins (large)", "quantity": 100.0, "unit_price": 7.25}]}
```

**Issues**: None.

---

## Document 20 — Invoice (AUD, letterhead layout)

**Raw Model Output**:
```
{"vendor": "Southern Cross Consulting", "invoice_number": "SCC-2025-0043", "date": "2025-01-15", "due_date": "2025-02-15", "currency": "AUD", "subtotal": 11000.0, "tax": 1100.0, "total": 12100.0, "line_items": [{"description": "Management Consulting (days)", "quantity": 10.0, "unit_price": 1100.0}]}
```

**Issues**: None.
