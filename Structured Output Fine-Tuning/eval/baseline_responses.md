# Baseline Model Responses (Llama 3.2-3B-Instruct, No Fine-Tuning)

**Model**: Llama-3.2-3B-Instruct (base, no LoRA)  
**Prompt**: "Extract all [invoice/purchase order] fields as JSON. Return ONLY a valid JSON object. No explanation, no markdown, no code fences."  
**Evaluation Set**: 20 held-out documents (NOT in training set)

---

## Document 1 — Invoice (USD, standard layout)

**Input**: Invoice from Redwood Analytics, INV-2025-5501, dated March 10, 2025...

**Raw Model Output**:
```
Sure! Here is the extracted JSON:

```json
{
  "vendor": "Redwood Analytics",
  "invoice_number": "INV-2025-5501",
  "date": "March 10, 2025",
  "due_date": "April 10, 2025",
  "currency": "USD",
  "subtotal": "$2,400.00",
  "tax": "$216.00",
  "total": "$2,616.00",
  "line_items": [
    {"description": "Data Pipeline Setup", "quantity": 1, "unit_price": "$2,400.00"}
  ]
}
```
```

**Issues**: Markdown fences, prose preamble, dates not YYYY-MM-DD, dollar signs in numbers, quantity is int not float.

---

## Document 2 — Invoice (EUR, email layout)

**Input**: Subject: Invoice EUR-2024-8832 from Schiller GmbH...

**Raw Model Output**:
```
{
  "vendor": "Schiller GmbH",
  "invoice_number": "EUR-2024-8832",
  "date": "2024-07-22",
  "due_date": "2024-08-22",
  "currency": "EUR",
  "subtotal": 3800.0,
  "tax": 722.0,
  "total": 4522.0,
  "line_items": [
    {"description": "Industrial Design Consultation", "quantity": 20, "unit_price": 190.0}
  ]
}
```

**Issues**: Quantity is int not float. Otherwise mostly correct — a lucky case.

---

## Document 3 — Invoice (USD, compact layout)

**Input**: QuickByte IT — Invoice QBI-0091 07/15/2024 (Due: 08/15/2024) [USD]...

**Raw Model Output**:
```
Here's the extracted information:

{
  "vendor": "QuickByte IT",
  "invoice_number": "QBI-0091",
  "date": "07/15/2024",
  "currency": "USD",
  "subtotal": 1750,
  "tax": 140,
  "total": 1890,
  "line_items": [
    {"description": "Network Troubleshooting", "quantity": 5, "unit_price": 350}
  ]
}

Let me know if you need anything else!
```

**Issues**: Prose preamble + postamble, date not YYYY-MM-DD, missing due_date key, numbers are ints not floats.

---

## Document 4 — Invoice (GBP, letterhead layout)

**Input**: ======== PEMBERTON & SONS LTD ======== INVOICE NUMBER: PS-INV-4420...

**Raw Model Output**:
```
```json
{
  "vendor": "Pemberton & Sons Ltd",
  "invoice_number": "PS-INV-4420",
  "date": "2024-11-03",
  "due_date": null,
  "currency": "GBP",
  "subtotal": 5200.00,
  "tax": 1040.00,
  "total_amount": 6240.00,
  "line_items": [
    {"description": "Heritage Restoration Services", "quantity": 1.0, "unit_price": 5200.00}
  ]
}
```
```

**Issues**: Markdown fences, wrong key name `total_amount` instead of `total`.

---

## Document 5 — Invoice (INR, narrative layout)

**Input**: This invoice (BNG-2024-7761) was issued by Tata Digital Solutions on 15 August 2024...

**Raw Model Output**:
```
Based on the document, here is the structured JSON:

{
  "vendor": "Tata Digital Solutions",
  "invoice_number": "BNG-2024-7761",
  "date": "2024-08-15",
  "due_date": "2024-09-15",
  "currency": "INR",
  "subtotal": 185000.00,
  "tax": 33300.00,
  "total": 218300.00,
  "line_items": [
    {"description": "ERP Implementation Phase 1", "quantity": 1.0, "unit_price": 125000.00},
    {"description": "Staff Training (days)", "quantity": 4.0, "unit_price": 15000.00}
  ]
}
```

**Issues**: Prose preamble ("Based on the document...").

---

## Document 6 — Invoice (USD, tabular layout, multi-item)

**Input**: Invoice from Cascade Creative Co. No.: CC-3392 | Date: 01/20/2025...

**Raw Model Output**:
```
{
  "vendor": "Cascade Creative Co.",
  "invoice_number": "CC-3392",
  "date": "01/20/2025",
  "due_date": "02/20/2025",
  "currency": "USD",
  "subtotal": 4350.00,
  "tax": 348.00,
  "total": 4698.00,
  "line_items": [
    {"description": "Brand Strategy Workshop", "quantity": 2.0, "unit_price": 1200.00},
    {"description": "Logo Redesign", "quantity": 1.0, "unit_price": 950.00},
    {"description": "Business Card Design", "quantity": 500.0, "unit_price": 2.00}
  ]
}
```

**Issues**: Dates not YYYY-MM-DD format.

---

## Document 7 — Invoice (USD, minimal layout, missing tax)

**Input**: Vendor: SunPeak Solar Inv: SP-8810 Dt: 2025-02-11 Cur: USD...

**Raw Model Output**:
```
{
  "vendor": "SunPeak Solar",
  "invoice_number": "SP-8810",
  "date": "2025-02-11",
  "due_date": null,
  "currency": "USD",
  "subtotal": 12500.00,
  "total": 12500.00,
  "line_items": [
    {"description": "Solar Panel Installation (10kW)", "quantity": 1.0, "unit_price": 12500.00}
  ]
}
```

**Issues**: Missing `tax` key entirely.

---

## Document 8 — Purchase Order (USD, standard layout)

**Input**: PURCHASE ORDER Buyer: Northwind Traders Supplier: Allied Components PO #: PO-2024-3301...

**Raw Model Output**:
```
Here is the extracted JSON:

```json
{
  "buyer": "Northwind Traders",
  "seller": "Allied Components",
  "purchase_order_number": "PO-2024-3301",
  "date": "2024-09-12",
  "delivery_date": "2024-10-12",
  "currency": "USD",
  "total": 8750.00,
  "items": [
    {"name": "Capacitor 100uF", "qty": 500, "price": 0.75},
    {"name": "Resistor 10k Ohm", "qty": 1000, "price": 0.15},
    {"name": "PCB Board Type-A", "qty": 200, "price": 3.50}
  ]
}
```
```

**Issues**: Markdown fences, prose preamble, wrong keys (`seller` → `supplier`, `purchase_order_number` → `po_number`, item keys wrong: `name`→`item_name`, `qty`→`quantity`, `price`→`unit_price`).

---

## Document 9 — Purchase Order (EUR, email layout)

**Input**: Subject: Purchase Order EU-PO-0094 Dear EuroTech Supplies...

**Raw Model Output**:
```
{
  "buyer": "Continental Manufacturing AG",
  "supplier": "EuroTech Supplies",
  "po_number": "EU-PO-0094",
  "date": "2024-06-18",
  "delivery_date": "2024-07-18",
  "currency": "EUR",
  "total": 15420.00,
  "items": [
    {"item_name": "Industrial Servo Motor", "quantity": 6.0, "unit_price": 2200.00},
    {"item_name": "Precision Bearing Set", "quantity": 12.0, "unit_price": 45.00}
  ]
}
```

**Issues**: None — valid JSON, correct schema, correct types. Rare clean baseline output.

---

## Document 10 — Purchase Order (USD, compact layout)

**Input**: Apex Corp → FastTrack Supplies | PO FT-7720 | 03/05/2025 [USD]...

**Raw Model Output**:
```
Sure, here is the data extracted as JSON:

{
  "buyer": "Apex Corp",
  "supplier": "FastTrack Supplies",
  "po_number": "FT-7720",
  "order_date": "2025-03-05",
  "expected_delivery": "2025-04-05",
  "currency": "USD",
  "total_amount": 3200.00,
  "ordered_items": [
    {"item": "Packing Tape (case)", "quantity": 50, "unit_cost": 12.00},
    {"item": "Bubble Wrap Roll", "quantity": 20, "unit_cost": 40.00}
  ]
}
```

**Issues**: Prose preamble, wrong keys throughout (`order_date`→`date`, `expected_delivery`→`delivery_date`, `total_amount`→`total`, `ordered_items`→`items`, `item`→`item_name`, `unit_cost`→`unit_price`). Quantity is int.

---

## Document 11 — Invoice (JPY, standard layout)

**Input**: INVOICE From: Sakura Technologies Inc. Invoice #: STI-2024-0088 Date: 2024/05/20...

**Raw Model Output**:
```
```json
{
  "vendor": "Sakura Technologies Inc.",
  "invoice_number": "STI-2024-0088",
  "date": "2024/05/20",
  "due_date": "2024/06/20",
  "currency": "JPY",
  "subtotal": 450000,
  "tax": 45000,
  "total": 495000,
  "line_items": [
    {"description": "Custom Software Module", "quantity": 1, "unit_price": 300000},
    {"description": "Integration Testing", "quantity": 3, "unit_price": 50000}
  ]
}
```
```

**Issues**: Markdown fences, dates not YYYY-MM-DD, all numbers are ints not floats.

---

## Document 12 — Invoice (USD, email layout, missing fields)

**Input**: Subject: Invoice #NVD-3310 from NovaDev Solutions Dear Client...

**Raw Model Output**:
```
The following is the extracted JSON from the invoice:

{
  "vendor": "NovaDev Solutions",
  "invoice_number": "NVD-3310",
  "date": "2025-01-08",
  "currency": "USD",
  "subtotal": 6800.00,
  "tax": 544.00,
  "total": 7344.00,
  "line_items": [
    {"description": "Full-Stack Development (hours)", "quantity": 40.0, "unit_price": 170.00}
  ]
}
```

**Issues**: Prose preamble, missing `due_date` key.

---

## Document 13 — Purchase Order (GBP, letterhead layout, multi-item)

**Input**: ======== PURCHASE ORDER ======== BUYER: Manchester Retail Holdings SUPPLIER: UK Parts Direct...

**Raw Model Output**:
```
{
  "buyer": "Manchester Retail Holdings",
  "supplier": "UK Parts Direct",
  "po_number": "MRH-PO-2290",
  "date": "2024-12-01",
  "delivery_date": "2025-01-15",
  "currency": "GBP",
  "total": 7840.00,
  "items": [
    {"item_name": "Shop Display Unit", "quantity": 4.0, "unit_price": 890.00},
    {"item_name": "LED Strip Lighting (meter)", "quantity": 100.0, "unit_price": 8.50},
    {"item_name": "Price Tag Holders (pack)", "quantity": 200.0, "unit_price": 3.20},
    {"item_name": "Checkout Counter", "quantity": 2.0, "unit_price": 1250.00}
  ]
}
```

**Issues**: None — valid and schema-compliant. Rare clean output.

---

## Document 14 — Invoice (USD, tabular, multi-item 4+)

**Input**: Invoice from Greenfield Landscaping No.: GL-5590 | Date: Sep 3, 2024...

**Raw Model Output**:
```
Here's the JSON representation:

{
  "company": "Greenfield Landscaping",
  "inv_no": "GL-5590",
  "invoice_date": "September 3, 2024",
  "payment_due": "October 3, 2024",
  "curr": "USD",
  "sub_total": 9200.00,
  "sales_tax": 736.00,
  "grand_total": 9936.00,
  "services": [
    {"service": "Lawn Mowing", "qty": 12, "rate": 150.00},
    {"service": "Tree Trimming", "qty": 4, "rate": 350.00},
    {"service": "Mulch Delivery (yards)", "qty": 20, "rate": 45.00},
    {"service": "Irrigation Repair", "qty": 1, "rate": 2800.00}
  ]
}
```

**Issues**: Prose preamble, ALL keys wrong (invented own schema: `company`, `inv_no`, `invoice_date`, `payment_due`, `curr`, `sub_total`, `sales_tax`, `grand_total`, `services` with `service`, `qty`, `rate`).

---

## Document 15 — Purchase Order (INR, standard layout)

**Input**: PURCHASE ORDER Buyer: Reliance Digital Supplier: Chennai Electronics Hub PO #: RD-PO-8834...

**Raw Model Output**:
```
```json
{
  "buyer": "Reliance Digital",
  "supplier": "Chennai Electronics Hub",
  "po_number": "RD-PO-8834",
  "date": "2024-10-20",
  "delivery_date": "2024-11-10",
  "currency": "INR",
  "total": 542000.0,
  "items": [
    {"item_name": "LCD Monitor 24-inch", "quantity": 50.0, "unit_price": 8500.0},
    {"item_name": "Wireless Keyboard+Mouse Combo", "quantity": 100.0, "unit_price": 1170.0}
  ]
}
```
```

**Issues**: Markdown fences only. Content is correct.

---

## Document 16 — Invoice (CAD, narrative layout)

**Input**: This invoice (MTL-2025-0172) was issued by Montréal Design House on February 28, 2025...

**Raw Model Output**:
```
Based on the provided document, I've extracted the following JSON:

{
  "vendor": "Montréal Design House",
  "invoice_number": "MTL-2025-0172",
  "date": "February 28, 2025",
  "due_date": "March 30, 2025",
  "currency": "CAD",
  "subtotal": 7500.00,
  "tax": 997.50,
  "total": 8497.50,
  "line_items": [
    {"description": "Interior Design Consultation", "quantity": 5.0, "unit_price": 900.00},
    {"description": "3D Rendering Package", "quantity": 1.0, "unit_price": 3000.00}
  ]
}

Note: All amounts are in Canadian Dollars.
```

**Issues**: Prose preamble + postamble/note, dates not YYYY-MM-DD.

---

## Document 17 — Purchase Order (USD, email layout, missing delivery)

**Input**: Subject: Purchase Order PO-2025-1190 Dear Consolidated Shipping...

**Raw Model Output**:
```
{
  "buyer": "Harbor Logistics Corp",
  "supplier": "Consolidated Shipping",
  "po_number": "PO-2025-1190",
  "date": "2025-02-14",
  "currency": "USD",
  "total": 22400.00,
  "items": [
    {"item_name": "Shipping Container 20ft", "quantity": 4.0, "unit_price": 5600.00}
  ]
}
```

**Issues**: Missing `delivery_date` key.

---

## Document 18 — Invoice (USD, standard layout, multi-item 5+)

**Input**: INVOICE From: Whole Earth Catering Invoice #: WEC-2024-3002 Date: 11/22/2024...

**Raw Model Output**:
```
{
  "vendor": "Whole Earth Catering",
  "invoice_number": "WEC-2024-3002",
  "date": "11/22/2024",
  "due_date": "12/22/2024",
  "currency": "USD",
  "subtotal": 4875.00,
  "tax": 390.00,
  "total": 5265.00,
  "line_items": [
    {"description": "Corporate Lunch Package", "quantity": 50.0, "unit_price": 35.00},
    {"description": "Beverage Service", "quantity": 50.0, "unit_price": 12.00},
    {"description": "Setup & Cleanup", "quantity": 1.0, "unit_price": 500.00},
    {"description": "Specialty Dessert Platter", "quantity": 5.0, "unit_price": 85.00},
    {"description": "Linen Tablecloth Rental", "quantity": 10.0, "unit_price": 25.00}
  ]
}
```

**Issues**: Dates not YYYY-MM-DD.

---

## Document 19 — Purchase Order (USD, tabular layout)

**Input**: PO: WH-PO-6655 From: Warehouse Plus → To: BulkBuy Distributors Date: 2025-03-01...

**Raw Model Output**:
```
I'll extract the purchase order details:

{
  "buyer": "Warehouse Plus",
  "supplier": "BulkBuy Distributors", 
  "po_number": "WH-PO-6655",
  "date": "2025-03-01",
  "delivery_date": "2025-03-15",
  "currency": "USD",
  "total": 14350.0,
  "items": [
    {"item_name": "Pallet Jack", "quantity": 3, "unit_price": 1200.00},
    {"item_name": "Shrink Wrap (roll)", "quantity": 50, "unit_price": 18.50},
    {"item_name": "Storage Bins (large)", "quantity": 100, "unit_price": 7.25}
  ]
}
```

**Issues**: Prose preamble, quantity values are ints not floats.

---

## Document 20 — Invoice (AUD, letterhead layout)

**Input**: ======== SOUTHERN CROSS CONSULTING ======== INVOICE NUMBER: SCC-2025-0043...

**Raw Model Output**:
```
```json
{
  "vendor": "Southern Cross Consulting",
  "invoice_number": "SCC-2025-0043",
  "date": "2025-01-15",
  "due_date": "2025-02-15",
  "currency": "AUD",
  "subtotal": 11000.0,
  "tax": 1100.0,
  "total": 12100.0,
  "line_items": [
    {"description": "Management Consulting (days)", "quantity": 10.0, "unit_price": 1100.0}
  ]
}
```
```

**Issues**: Markdown code fences wrapping the output.
