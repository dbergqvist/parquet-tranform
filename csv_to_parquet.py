#!/usr/bin/env python3
"""
Convert CSV file to Parquet format with proper data type handling.
"""

import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa
from datetime import datetime
import sys
import os

def convert_csv_to_parquet(csv_file_path, output_path=None):
    """
    Convert CSV file to Parquet format.
    
    Args:
        csv_file_path (str): Path to the CSV file
        output_path (str): Optional output path for Parquet file
    """
    
    if not os.path.exists(csv_file_path):
        print(f"Error: CSV file '{csv_file_path}' not found.")
        return False
    
    try:
        # Read CSV file
        print(f"Reading CSV file: {csv_file_path}")
        df = pd.read_csv(csv_file_path)
        
        print(f"CSV loaded successfully. Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        
        # Convert date columns to proper datetime format
        date_columns = [col for col in df.columns if 'date' in col.lower()]
        for col in date_columns:
            if col in df.columns:
                # Convert to datetime, handling empty strings and NaN
                df[col] = pd.to_datetime(df[col], errors='coerce')
                print(f"Converted '{col}' to datetime")
        
        # Convert boolean columns
        boolean_columns = ['is_required', 'is_latest_version']
        for col in boolean_columns:
            if col in df.columns:
                # Handle 'FALSE'/'TRUE' strings and convert to boolean
                df[col] = df[col].map({'FALSE': False, 'TRUE': True, False: False, True: True})
                print(f"Converted '{col}' to boolean")
        
        # Generate output filename if not provided
        if output_path is None:
            base_name = os.path.splitext(csv_file_path)[0]
            output_path = f"{base_name}.parquet"
        
        # Write to Parquet
        print(f"Writing Parquet file: {output_path}")
        df.to_parquet(output_path, index=False, engine='pyarrow')
        
        # Get file sizes for comparison
        csv_size = os.path.getsize(csv_file_path)
        parquet_size = os.path.getsize(output_path)
        compression_ratio = (1 - parquet_size / csv_size) * 100
        
        print(f"\nConversion completed successfully!")
        print(f"CSV size: {csv_size:,} bytes")
        print(f"Parquet size: {parquet_size:,} bytes")
        print(f"Compression: {compression_ratio:.1f}% smaller")
        
        return True
        
    except Exception as e:
        print(f"Error during conversion: {str(e)}")
        return False

def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) < 2:
        print("Usage: python csv_to_parquet.py <csv_file> [output_file]")
        print("Example: python csv_to_parquet.py data.csv")
        print("Example: python csv_to_parquet.py data.csv output.parquet")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    success = convert_csv_to_parquet(csv_file, output_file)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()