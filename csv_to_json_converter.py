#!/usr/bin/env python3
"""
CSV to JSON Converter
A robust and efficient tool to convert CSV files to JSON format with advanced features.

Features:
- Flexible input/output file paths
- Header handling (auto-detect or manual)
- Data validation and error handling
- Multiple encoding support
- Large file handling with chunked processing
- Custom delimiters support
- Command-line interface
- Pretty print option
- Progress tracking for large files
"""

import csv
import json
import argparse
import sys
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import pandas as pd
from tqdm import tqdm


class CSVToJSONConverter:
    """A comprehensive CSV to JSON converter with advanced features."""
    
    def __init__(self):
        self.supported_encodings = ['utf-8', 'utf-16', 'latin-1', 'cp1252']
        
    def detect_encoding(self, file_path: str) -> str:
        """Detect the encoding of a CSV file."""
        import chardet
        
        try:
            with open(file_path, 'rb') as file:
                raw_data = file.read(10000)  # Read first 10KB
                result = chardet.detect(raw_data)
                return result['encoding'] or 'utf-8'
        except Exception:
            return 'utf-8'  # Default fallback
    
    def validate_csv_file(self, file_path: str) -> bool:
        """Validate if the CSV file exists and is readable."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        
        if not os.path.isfile(file_path):
            raise ValueError(f"Path is not a file: {file_path}")
        
        if os.path.getsize(file_path) == 0:
            raise ValueError(f"CSV file is empty: {file_path}")
        
        return True
    
    def detect_delimiter(self, file_path: str, encoding: str = 'utf-8') -> str:
        """Auto-detect CSV delimiter."""
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                sample = file.read(1024)
                sniffer = csv.Sniffer()
                delimiter = sniffer.sniff(sample).delimiter
                return delimiter
        except Exception:
            return ','  # Default to comma
    
    def convert_with_pandas(self, 
                          csv_file: str,
                          json_file: str,
                          delimiter: str = ',',
                          encoding: str = 'utf-8',
                          has_headers: bool = True,
                          chunk_size: Optional[int] = None,
                          pretty_print: bool = False) -> Dict[str, Any]:
        """
        Convert CSV to JSON using pandas for better performance and handling.
        
        Args:
            csv_file: Path to input CSV file
            json_file: Path to output JSON file
            delimiter: CSV delimiter character
            encoding: File encoding
            has_headers: Whether CSV has header row
            chunk_size: Process file in chunks for large files
            pretty_print: Format JSON output for readability
        
        Returns:
            Dict with conversion statistics
        """
        try:
            # Validate input file
            self.validate_csv_file(csv_file)
            
            # Auto-detect encoding if not specified
            if encoding == 'auto':
                encoding = self.detect_encoding(csv_file)
            
            # Auto-detect delimiter if not specified
            if delimiter == 'auto':
                delimiter = self.detect_delimiter(csv_file, encoding)
            
            print(f"Reading CSV file: {csv_file}")
            print(f"Using encoding: {encoding}, delimiter: '{delimiter}'")
            
            # Determine headers
            header = 0 if has_headers else None
            
            # Handle large files with chunking
            if chunk_size:
                return self._convert_with_chunks(csv_file, json_file, delimiter, 
                                               encoding, header, chunk_size, pretty_print)
            
            # Read entire file for smaller files
            df = pd.read_csv(csv_file, delimiter=delimiter, encoding=encoding, 
                           header=header, na_filter=False)
            
            # Convert DataFrame to list of dictionaries
            if has_headers:
                json_data = df.to_dict('records')
            else:
                # Generate column names if no headers
                json_data = df.to_dict('records')
                # Rename columns to col_0, col_1, etc.
                for i, record in enumerate(json_data):
                    json_data[i] = {f"col_{j}": value for j, value in enumerate(record.values())}
            
            # Write JSON file
            print(f"Writing JSON file: {json_file}")
            with open(json_file, 'w', encoding='utf-8') as f:
                if pretty_print:
                    json.dump(json_data, f, indent=2, ensure_ascii=False)
                else:
                    json.dump(json_data, f, ensure_ascii=False)
            
            stats = {
                'status': 'success',
                'input_file': csv_file,
                'output_file': json_file,
                'total_rows': len(json_data),
                'total_columns': len(df.columns) if not df.empty else 0,
                'encoding_used': encoding,
                'delimiter_used': delimiter
            }
            
            return stats
            
        except Exception as e:
            return {
                'status': 'error',
                'error_message': str(e),
                'input_file': csv_file,
                'output_file': json_file
            }
    
    def _convert_with_chunks(self, csv_file: str, json_file: str, delimiter: str,
                           encoding: str, header: Optional[int], chunk_size: int,
                           pretty_print: bool) -> Dict[str, Any]:
        """Handle large files by processing in chunks."""
        print(f"Processing large file in chunks of {chunk_size} rows...")
        
        try:
            all_data = []
            total_rows = 0
            
            # Get total rows for progress bar
            total_lines = sum(1 for _ in open(csv_file, 'r', encoding=encoding))
            if header is not None:
                total_lines -= 1  # Subtract header row
            
            chunk_reader = pd.read_csv(csv_file, delimiter=delimiter, encoding=encoding,
                                     header=header, chunksize=chunk_size, na_filter=False)
            
            with tqdm(total=total_lines, desc="Processing rows") as pbar:
                for chunk in chunk_reader:
                    chunk_data = chunk.to_dict('records')
                    all_data.extend(chunk_data)
                    total_rows += len(chunk_data)
                    pbar.update(len(chunk_data))
            
            # Write JSON file
            print(f"Writing JSON file: {json_file}")
            with open(json_file, 'w', encoding='utf-8') as f:
                if pretty_print:
                    json.dump(all_data, f, indent=2, ensure_ascii=False)
                else:
                    json.dump(all_data, f, ensure_ascii=False)
            
            return {
                'status': 'success',
                'input_file': csv_file,
                'output_file': json_file,
                'total_rows': total_rows,
                'encoding_used': encoding,
                'delimiter_used': delimiter,
                'processed_in_chunks': True
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error_message': str(e),
                'input_file': csv_file,
                'output_file': json_file
            }
    
    def convert_basic(self, csv_file: str, json_file: str, delimiter: str = ',',
                     encoding: str = 'utf-8', has_headers: bool = True) -> Dict[str, Any]:
        """
        Basic CSV to JSON conversion using built-in csv module.
        Useful for simple conversions without pandas dependency.
        """
        try:
            self.validate_csv_file(csv_file)
            
            json_data = []
            
            with open(csv_file, 'r', encoding=encoding) as csvfile:
                if has_headers:
                    reader = csv.DictReader(csvfile, delimiter=delimiter)
                    for row in reader:
                        json_data.append(dict(row))
                else:
                    reader = csv.reader(csvfile, delimiter=delimiter)
                    for i, row in enumerate(reader):
                        row_dict = {f"col_{j}": value for j, value in enumerate(row)}
                        json_data.append(row_dict)
            
            with open(json_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(json_data, jsonfile, indent=2, ensure_ascii=False)
            
            return {
                'status': 'success',
                'input_file': csv_file,
                'output_file': json_file,
                'total_rows': len(json_data),
                'method': 'basic_csv_module'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error_message': str(e),
                'input_file': csv_file,
                'output_file': json_file
            }


def main():
    """Command-line interface for the CSV to JSON converter."""
    parser = argparse.ArgumentParser(
        description="Convert CSV files to JSON format with advanced features",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python csv_to_json_converter.py input.csv output.json
  python csv_to_json_converter.py input.csv output.json --delimiter ";" --encoding utf-16
  python csv_to_json_converter.py large_file.csv output.json --chunk-size 1000 --pretty
  python csv_to_json_converter.py data.csv result.json --no-headers --basic
        """
    )
    
    parser.add_argument('input_csv', help='Path to input CSV file')
    parser.add_argument('output_json', help='Path to output JSON file')
    parser.add_argument('--delimiter', '-d', default='auto', 
                       help='CSV delimiter (default: auto-detect)')
    parser.add_argument('--encoding', '-e', default='auto',
                       help='File encoding (default: auto-detect)')
    parser.add_argument('--no-headers', action='store_true',
                       help='CSV file has no header row')
    parser.add_argument('--chunk-size', '-c', type=int,
                       help='Process large files in chunks of this size')
    parser.add_argument('--pretty', '-p', action='store_true',
                       help='Pretty print JSON output')
    parser.add_argument('--basic', action='store_true',
                       help='Use basic csv module instead of pandas')
    
    args = parser.parse_args()
    
    # Initialize converter
    converter = CSVToJSONConverter()
    
    # Determine if file has headers
    has_headers = not args.no_headers
    
    # Choose conversion method
    if args.basic:
        print("Using basic CSV module for conversion...")
        result = converter.convert_basic(
            args.input_csv,
            args.output_json,
            delimiter=args.delimiter if args.delimiter != 'auto' else ',',
            encoding=args.encoding if args.encoding != 'auto' else 'utf-8',
            has_headers=has_headers
        )
    else:
        print("Using pandas for advanced conversion...")
        result = converter.convert_with_pandas(
            args.input_csv,
            args.output_json,
            delimiter=args.delimiter,
            encoding=args.encoding,
            has_headers=has_headers,
            chunk_size=args.chunk_size,
            pretty_print=args.pretty
        )
    
    # Display results
    if result['status'] == 'success':
        print("\n✅ Conversion completed successfully!")
        print(f"📁 Input file: {result['input_file']}")
        print(f"📄 Output file: {result['output_file']}")
        print(f"📊 Total rows: {result.get('total_rows', 'N/A')}")
        if 'total_columns' in result:
            print(f"📋 Total columns: {result['total_columns']}")
        if 'encoding_used' in result:
            print(f"🔤 Encoding: {result['encoding_used']}")
        if 'delimiter_used' in result:
            print(f"🔸 Delimiter: '{result['delimiter_used']}'")
    else:
        print("\n❌ Conversion failed!")
        print(f"Error: {result['error_message']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
