"""
Fixed-Width Data Extraction from .DAT Files
Extracts customer data from legacy binary files into structured CSV format.
"""

import csv
import re


def extract_phone_digits(phone_str):
    """Extract only numeric digits from phone number."""
    digits = re.sub(r'\D', '', phone_str)
    return digits if digits else '(None)'


def clean_field(field):
    """Trim whitespace from field."""
    return field.strip()


def split_name(name_field):
    """Split 'LAST, FIRST' format into separate components with title case."""
    name_clean = clean_field(name_field)
    
    if ',' in name_clean:
        parts = name_clean.split(',', 1)  # Split at first comma only
        last_name = parts[0].strip().title()
        first_name = parts[1].strip().title()
    else:
        # If no comma found, treat entire field as last name
        last_name = name_clean.title()
        first_name = ''
    
    return last_name, first_name


def is_empty_record(record_data):
    """Check if record should be skipped (starts with null byte or no name data)."""
    # Check if starts with null byte
    if record_data[0:1] == b'\x00':
        return True
    
    # Check if name field (first 30 bytes) contains any non-null data
    name_field = record_data[0:30].decode('latin-1', errors='replace').strip()
    if not name_field or name_field == '\x00' * len(name_field):
        return True
    
    return False


def extract_customer_data(dat_file_path, output_csv_path):
    """
    Extract customer data from fixed-width binary .DAT file.
    
    Args:
        dat_file_path: Path to input .DAT file
        output_csv_path: Path to output CSV file
    """
    RECORD_SIZE = 512
    
    # Field positions and lengths
    NAME_START = 0
    NAME_LENGTH = 30
    ADDRESS_START = 30
    ADDRESS_LENGTH = 26
    CITY_START = 56
    CITY_LENGTH = 15
    STATE_START = 71
    STATE_LENGTH = 7
    PHONE_START = 78
    PHONE_LENGTH = 12
    ID_NUMBER_START = 132
    ID_NUMBER_LENGTH = 20
    ID_TYPE_START = 194
    ID_TYPE_LENGTH = 5
    
    records_processed = 0
    records_exported = 0
    records_skipped = 0
    
    with open(dat_file_path, 'rb') as dat_file:
        with open(output_csv_path, 'w', newline='', encoding='utf-8') as csv_file:
            csv_writer = csv.writer(csv_file)
            
            # Write header
            csv_writer.writerow([
                'Last Name', 'First Name', 'Address', 'City', 
                'State', 'Phone', 'ID Number', 'ID Type'
            ])
            
            while True:
                # Read exactly 512 bytes
                record_data = dat_file.read(RECORD_SIZE)
                
                # End of file
                if len(record_data) == 0:
                    break
                
                # Ensure we have complete record (should be 512 bytes)
                if len(record_data) != RECORD_SIZE:
                    print(f"Warning: Incomplete record at end of file ({len(record_data)} bytes). Skipping.")
                    break
                
                records_processed += 1
                
                # Skip empty records
                if is_empty_record(record_data):
                    records_skipped += 1
                    continue
                
                # Extract fields using Latin-1 encoding
                try:
                    name_field = record_data[NAME_START:NAME_START + NAME_LENGTH].decode('latin-1')
                    address = record_data[ADDRESS_START:ADDRESS_START + ADDRESS_LENGTH].decode('latin-1')
                    city = record_data[CITY_START:CITY_START + CITY_LENGTH].decode('latin-1')
                    state = record_data[STATE_START:STATE_START + STATE_LENGTH].decode('latin-1')
                    phone_raw = record_data[PHONE_START:PHONE_START + PHONE_LENGTH].decode('latin-1')
                    id_number = record_data[ID_NUMBER_START:ID_NUMBER_START + ID_NUMBER_LENGTH].decode('latin-1')
                    id_type = record_data[ID_TYPE_START:ID_TYPE_START + ID_TYPE_LENGTH].decode('latin-1')
                    
                    # Split and clean name (apply title case)
                    last_name, first_name = split_name(name_field)
                    
                    # Clean other fields
                    address = clean_field(address)
                    city = clean_field(city)
                    state = clean_field(state)
                    phone = extract_phone_digits(phone_raw)
                    id_number = clean_field(id_number)
                    id_type = clean_field(id_type)
                    
                    # Write to CSV
                    csv_writer.writerow([
                        last_name, first_name, address, city,
                        state, phone, id_number, id_type
                    ])
                    
                    records_exported += 1
                    
                except Exception as e:
                    print(f"Error processing record {records_processed}: {e}")
                    records_skipped += 1
                    continue
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"Extraction Complete!")
    print(f"{'='*60}")
    print(f"Total records processed: {records_processed}")
    print(f"Records exported:        {records_exported}")
    print(f"Records skipped:         {records_skipped}")
    print(f"\nOutput file: {output_csv_path}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    # File paths
    input_file = "CUSTOMER5-1.DAT"
    output_file = "customer_data_cleaned.csv"
    
    print(f"\nStarting data extraction from {input_file}...")
    print(f"Record size: 512 bytes")
    print(f"Encoding: Latin-1 (ISO-8859-1)\n")
    
    extract_customer_data(input_file, output_file)
