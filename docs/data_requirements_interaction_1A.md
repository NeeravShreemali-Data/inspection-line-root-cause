# Data Requirements: Recording Received Parts (Interaction 1A)

*From my INFO8136 Case Study 1 work. Before any inspection analysis is possible, the parts have to be recorded correctly when they arrive. This is the data collection plan I designed for that step.*

## Data elements

| ID | Element | Validation rule | SQL type | Source |
|---|---|---|---|---|
| M1 | Receiver ID | Must match the authorised receiver list (format `REC001`) | VARCHAR(10) | Receiver DB |
| M2 | Date Received | System-captured, `YYYY-MM-DD` | DATE | System timestamp |
| M3 | Part ID | Must match the part catalogue (format `PART123`) | VARCHAR(20) | Part master DB |
| M4 | Start Time | System-generated, `HH:MM:SS` | TIME | System clock |
| M5 | Quantity Received | Positive integer (> 0) | INTEGER | Delivery manifest |
| M6 | Maker ID | Must match a known supplier code | VARCHAR(10) | Supplier registry |
| M7 | Receiving Location | Must match a predefined dock or zone | VARCHAR(30) | Warehouse map |

## Risks and controls

| Risk | What could go wrong | Control |
|---|---|---|
| Invalid receiver ID | Receiver not registered | Dropdown, validated against the registry |
| Missing date | Date not captured or corrupted | Auto-capture with enforced format |
| Wrong part ID | Part not in the catalogue | Cross-check against the part master list |
| Clock failure | Time not logged | Backup timestamp and sync alerts |
| Bad quantity | Zero or negative entered | Numeric validation with an error alert |
| Unknown maker | Supplier not in the database | Lookup against the supplier list |
| Unknown location | Zone not identified | Auto-complete zones, no free text |

## Principle

Anything incomplete, outside accepted ranges or not matching master records is flagged at entry, not discovered later in analysis. Bad data at receiving flows straight into inspection counts, capacity planning and supplier billing.
