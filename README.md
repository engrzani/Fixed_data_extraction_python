# Fixed-Width Data Extraction from .DAT Files

Python script to extract customer data from legacy binary files (.DAT format) into structured CSV format.

## Overview

This tool processes fixed-width binary data files from legacy systems and exports clean, structured CSV files with proper formatting.

## Features

- ✅ Reads fixed-width binary .DAT files (512 bytes per record)
- ✅ Handles legacy character encoding (Latin-1/ISO-8859-1)
- ✅ Splits "LAST, FIRST" name format into separate columns
- ✅ Applies title case formatting to names
- ✅ Extracts numeric digits from phone numbers
- ✅ Trims whitespace from all fields
- ✅ Skips empty/null records
- ✅ Outputs clean CSV with proper headers

## Technical Specifications

### File Format
- **Format:** Fixed-width binary
- **Record Size:** 512 bytes per customer entry
- **Encoding:** Latin-1 (ISO-8859-1)

### Field Mapping

| Field | Start Position | Length | Notes |
|-------|---------------|--------|-------|
| Name | 0 | 30 | Format: "LAST, FIRST" - split at first comma |
| Address | 30 | 26 | |
| City | 56 | 15 | |
| State | 71 | 7 | |
| Phone | 78 | 12 | Extract numeric digits only |
| ID Number | 132 | 20 | |
| ID Type | 194 | 5 | Common values: "DL" or "ID" |

## Usage

```bash
python extract_customer_data.py
```

The script will:
1. Read from `CUSTOMER5-1.DAT` (or modify the input filename in the script)
2. Process all 512-byte records
3. Export to `customer_data_cleaned.csv`

## Output Format

CSV file with the following headers:
```
Last Name, First Name, Address, City, State, Phone, ID Number, ID Type
```

### Example Output

```csv
Last Name,First Name,Address,City,State,Phone,ID Number,ID Type
Hadden,George Fredderick,21498 HIGHLAND LAKES BLVD,MIAMI,FL,8958109,H350-306-57-456,DL
Rodriguez,Eddy,13885 NE 4 AV,MIAMI,FL,3058933072,R362-200-78-260,DL
Mizrahi,Sam,16919 NBAY RD 921,NM,FL,3055454134,M260-780-49-385,DL
```

## Data Cleaning

The script automatically:
- Converts names to title case (e.g., "SMITH" → "Smith")
- Removes leading/trailing whitespace
- Extracts only numeric digits from phone numbers
- Handles missing phone numbers with "(None)"
- Skips records starting with null bytes

## Requirements

- Python 3.x
- Standard library only (csv, re)

## License

MIT License
