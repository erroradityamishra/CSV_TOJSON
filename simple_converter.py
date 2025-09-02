#!/usr/bin/env python3
"""
Simple CSV to JSON converter wrapper for easy usage.
This provides a streamlined interface for common conversion tasks.
"""

from csv_to_json_converter import CSVToJSONConverter
import argparse
import sys
import os


def simple_convert(csv_file, json_file=None, pretty=True):
    """
    Simple function to convert CSV to JSON with sensible defaults.
    
    Args:
        csv_file: Path to CSV file
        json_file: Path to output JSON file (auto-generated if None)
        pretty: Whether to format JSON nicely (default: True)
    
    Returns:
        Path to created JSON file
    """
    
    # Auto-generate output filename if not provided
    if json_file is None:
        base_name = os.path.splitext(csv_file)[0]
        json_file = f"{base_name}.json"
    
    # Create converter instance
    converter = CSVToJSONConverter()
    
    # Convert with auto-detection
    result = converter.convert_with_pandas(
        csv_file=csv_file,
        json_file=json_file,
        delimiter='auto',
        encoding='auto',
        has_headers=True,
        pretty_print=pretty
    )
    
    if result['status'] == 'success':
        print(f"✅ Successfully converted '{csv_file}' to '{json_file}'")
        print(f"📊 Processed {result['total_rows']} rows with {result['total_columns']} columns")
        return json_file
    else:
        print(f"❌ Conversion failed: {result['error_message']}")
        return None


def main():
    """Simple command-line interface."""
    parser = argparse.ArgumentParser(
        description="Simple CSV to JSON converter",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python simple_converter.py data.csv
  python simple_converter.py data.csv output.json
  python simple_converter.py data.csv --compact
        """
    )
    
    parser.add_argument('csv_file', help='CSV file to convert')
    parser.add_argument('json_file', nargs='?', help='Output JSON file (optional)')
    parser.add_argument('--compact', action='store_true', 
                       help='Compact JSON output (no pretty printing)')
    
    args = parser.parse_args()
    
    # Check if CSV file exists
    if not os.path.exists(args.csv_file):
        print(f"❌ Error: CSV file '{args.csv_file}' not found!")
        sys.exit(1)
    
    # Convert file
    output_file = simple_convert(
        csv_file=args.csv_file,
        json_file=args.json_file,
        pretty=not args.compact
    )
    
    if output_file is None:
        sys.exit(1)


if __name__ == "__main__":
    main()
