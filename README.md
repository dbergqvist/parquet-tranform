# CSV to Parquet Converter

A Python utility to convert CSV files to Parquet format with intelligent data type handling.

## Features

- **Automatic data type detection** - Converts date columns to datetime and boolean strings to proper booleans
- **Smart column handling** - Identifies and properly formats date fields (`*_date` columns)
- **Boolean parsing** - Converts 'TRUE'/'FALSE' strings to native boolean types
- **Compression reporting** - Shows file size comparison and compression ratio
- **Error handling** - Graceful handling of malformed dates and missing values

## Requirements

```bash
pip install pandas pyarrow
```

## Usage

### Basic conversion (auto-generates output filename):
```bash
python csv_to_parquet.py input_file.csv
```

### Specify custom output filename:
```bash
python csv_to_parquet.py input_file.csv output_file.parquet
```

## Input Format

The script accepts any CSV file but is optimized for datasets containing:

- **Date columns** - Any column with 'date' in the name
- **Boolean columns** - Specifically handles `is_required` and `is_latest_version` fields
- **Mixed data types** - Strings, numbers, dates, and booleans

### Example Input CSV Structure:
```csv
email,user_id,course_id,due_date,created_date,is_required,course_type,course_duration
john.doe@example.com,123e4567,ABC123,2025-04-14,2024-03-06,FALSE,native:self-paced,0:30:00
jane.smith@example.com,456e7890,DEF456,2025-06-01,2024-03-15,TRUE,native:live,1:00:00
```

## Output Format

The script generates a Parquet file with optimized data types:

- **Date strings** → `datetime64[ns]` (pandas datetime)
- **'TRUE'/'FALSE'** → `boolean` 
- **Numeric strings** → Appropriate numeric types
- **Empty/null values** → Properly handled nulls

### Example Output:
```
Reading CSV file: data.csv
CSV loaded successfully. Shape: (100, 15)
Converted 'due_date' to datetime
Converted 'created_date' to datetime
Converted 'is_required' to boolean
Writing Parquet file: data.parquet

Conversion completed successfully!
CSV size: 25,430 bytes
Parquet size: 18,920 bytes
Compression: 25.6% smaller
```

## Data Type Conversions

| Input Type | Output Type | Notes |
|------------|-------------|-------|
| Date strings (YYYY-MM-DD) | `datetime64[ns]` | Handles empty dates as NaT |
| 'TRUE'/'FALSE' strings | `boolean` | Case-sensitive conversion |
| Numeric strings | `int64`/`float64` | Automatic type inference |
| Other strings | `object` | Preserved as-is |

## Error Handling

- **Invalid dates**: Converted to `NaT` (Not a Time) values
- **Missing files**: Clear error message with usage instructions
- **Malformed data**: Graceful handling with error reporting
- **Permission issues**: File access error reporting

## Benefits of Parquet Format

- **Columnar storage** - Better compression and query performance
- **Schema preservation** - Maintains data types across systems
- **Cross-platform** - Works with pandas, Apache Spark, BigQuery, etc.
- **Efficient analytics** - Optimized for data analysis workflows