# Bill of Lading Tracking Module (`bol_tracking`)

## Overview

This Odoo 16 custom module implements end-to-end Bill of Lading (BOL) tracking
with automatic propagation across the procurement and accounting chain:

```
Purchase Order (user input)
    └── Landed Cost        (related, stored)
            └── Account Move       (related, stored, indexed)
                    └── Account Move Line  (related, stored, indexed)
                                               ↑ Filterable in General Ledger
```

---

## Installation

1. Copy the `bol_tracking` folder into your Odoo `addons` directory (or a custom
   addons path configured in `odoo.conf`).

2. Restart the Odoo service:
   ```bash
   sudo systemctl restart odoo
   # or
   ./odoo-bin -c odoo.conf -u bol_tracking
   ```

3. In the Odoo backend: **Settings → Apps → Update App List**, then search for
   "Bill of Lading Tracking" and click **Install**.

---

## Module Structure

```
bol_tracking/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── purchase_order.py       # Source of truth — bill_of_lading Char field
│   ├── stock_landed_cost.py    # purchase_id M2O + related bill_of_lading
│   ├── account_move.py         # landed_cost_id M2O + related bill_of_lading
│   └── account_move_line.py    # related bill_of_lading (stored, indexed)
└── views/
    ├── purchase_order_views.xml
    ├── stock_landed_cost_views.xml
    └── account_move_views.xml
```

---

## How to Use

### Step 1 — Enter BOL on the Purchase Order
Open any confirmed Purchase Order. You will see a **Bill of Lading** field
in the form. Enter the BOL reference (e.g. `MBOL-2024-001234`).

### Step 2 — Link Landed Cost to the Purchase Order
When creating a Landed Cost (Inventory → Operations → Landed Costs):
- Set the **Purchase Order** field to the relevant PO.
- The **Bill of Lading** field will populate automatically (read-only).

### Step 3 — Validate the Landed Cost
Click **Validate**. Odoo creates the Journal Entry. The module automatically
sets `landed_cost_id` on the new Account Move.

### Step 4 — Filter the General Ledger
Go to **Accounting → Reporting → General Ledger**.
- In the search bar, click the dropdown and select **Bill of Lading**.
- Type the BOL reference to see all lines (Freight, Insurance, Stock
  Valuation, etc.) belonging to that shipment.
- Use **Group By → Bill of Lading** to aggregate totals per shipment.

---

## Migrating Existing Records

If you have existing Landed Costs and Journal Entries that pre-date this
module, run the following SQL and Odoo shell commands after installation.

### A) Link existing Landed Costs to their Purchase Orders

In many setups, the Landed Cost already references a vendor bill that traces
back to a PO. You may need to set `purchase_id` manually on older records, or
run a one-time script.

**Odoo shell script** (`odoo-bin shell -c odoo.conf`):

```python
# Example: backfill purchase_id on landed costs that share a vendor bill
# with a single purchase order.
LandedCost = env['stock.landed.cost']
for lc in LandedCost.search([('purchase_id', '=', False), ('vendor_bill_id', '!=', False)]):
    bill = lc.vendor_bill_id
    # Find POs linked to this vendor bill
    pos = bill.invoice_line_ids.mapped('purchase_line_id.order_id')
    if len(pos) == 1:
        lc.purchase_id = pos
        print(f"Linked LC {lc.name} → PO {pos.name}")
env.cr.commit()
```

### B) Recompute stored related fields

After setting `purchase_id`, trigger a recompute of stored related fields:

```python
# In Odoo shell
LandedCost = env['stock.landed.cost']
lcs = LandedCost.search([('purchase_id', '!=', False)])
lcs._compute_field_value(LandedCost._fields['bill_of_lading'])
env.cr.commit()

AccountMove = env['account.move']
moves = AccountMove.search([('landed_cost_id', '!=', False)])
moves._compute_field_value(AccountMove._fields['bill_of_lading'])
env.cr.commit()

AccountMoveLine = env['account.move.line']
lines = AccountMoveLine.search([('move_id.landed_cost_id', '!=', False)])
lines._compute_field_value(AccountMoveLine._fields['bill_of_lading'])
env.cr.commit()
print("Recompute complete.")
```

### C) Direct SQL recompute (fastest for large datasets)

```sql
-- Step 1: update account_move from stock_landed_cost
UPDATE account_move am
SET bill_of_lading = lc.bill_of_lading
FROM stock_landed_cost lc
WHERE am.landed_cost_id = lc.id
  AND lc.bill_of_lading IS NOT NULL;

-- Step 2: cascade to account_move_line
UPDATE account_move_line aml
SET bill_of_lading = am.bill_of_lading
FROM account_move am
WHERE aml.move_id = am.id
  AND am.bill_of_lading IS NOT NULL;
```

---

## Technical Notes

| Model | Field | Type | stored | index |
|---|---|---|---|---|
| `purchase.order` | `bill_of_lading` | Char | ✓ (native) | — |
| `stock.landed.cost` | `purchase_id` | Many2one | ✓ | ✓ |
| `stock.landed.cost` | `bill_of_lading` | Char (related) | ✓ | — |
| `account.move` | `landed_cost_id` | Many2one | ✓ | ✓ |
| `account.move` | `bill_of_lading` | Char (related) | ✓ | ✓ |
| `account.move.line` | `bill_of_lading` | Char (related) | ✓ | ✓ |

### Why `store=True` on related fields?
Odoo related fields without `store=True` are computed at read-time via JOIN or
Python loop — they cannot be used in `domain` filters or SQL `WHERE` clauses.
`store=True` writes the value to a real database column, enabling fast
filtering in the General Ledger even with millions of move lines.

### Why `index=True` on `account.move.line`?
The General Ledger report queries `account.move.line` with potentially millions
of rows. A B-tree index on `bill_of_lading` reduces a full-table scan to an
index seek, making BOL-filtered GL reports near-instant.

---

## Compatibility

- **Odoo Version**: 16.0
- **Required Modules**: `purchase`, `stock_landed_costs`, `account`
- **License**: LGPL-3
