# Fixed-Width Data Extraction from .DAT Files

Extract customer data from legacy binary .DAT files into clean CSV format.

## Usage

```bash
python extract_customer_data.py
```

Reads `CUSTOMER5-1.DAT` and creates `customer_data_cleaned.csv`

## Output Format

```csv
Last Name,First Name,Address,City,State,Phone,ID Number,ID Type
Hadden,George Fredderick,21498 HIGHLAND LAKES BLVD,MIAMI,FL,8958109,H350-306-57-456,DL
Rodriguez,Eddy,13885 NE 4 AV,MIAMI,FL,3058933072,R362-200-78-260,DL
```

## Field Mapping

| Field | Position | Length |
|-------|----------|--------|
| Name (LAST, FIRST) | 0 | 30 |
| Address | 30 | 26 |
| City | 56 | 15 |
| State | 71 | 7 |
| Phone | 78 | 12 |
| ID Number | 132 | 20 |
| ID Type | 194 | 5 |

**Record Size:** 512 bytes | **Encoding:** Latin-1

## Requirements

Python 3.x (standard library only)
