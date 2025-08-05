#!/usr/bin/env python3
"""
Verify the Parquet file conversion.
"""

import pandas as pd
import sys

def verify_parquet(parquet_file):
    """Verify the Parquet file by reading it and showing basic info."""
    try:
        # Read the Parquet file
        df = pd.read_parquet(parquet_file)
        
        print(f"Successfully read Parquet file: {parquet_file}")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print("\nData types:")
        print(df.dtypes)
        print("\nFirst few rows:")
        print(df.head())
        
        return True
        
    except Exception as e:
        print(f"Error reading Parquet file: {str(e)}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_parquet.py <parquet_file>")
        sys.exit(1)
    
    success = verify_parquet(sys.argv[1])
    sys.exit(0 if success else 1)