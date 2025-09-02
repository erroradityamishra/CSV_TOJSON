#!/usr/bin/env python3
"""
Batch CSV to JSON converter for processing multiple files at once.
"""

import os
import glob
from pathlib import Path
from csv_to_json_converter import CSVToJSONConverter
import argparse
from tqdm import tqdm


def batch_convert(input_pattern, output_dir=None, pretty=True, recursive=False):
    """
    Convert multiple CSV files to JSON format.
    
    Args:
        input_pattern: Glob pattern for CSV files (e.g., "*.csv", "data/*.csv")
        output_dir: Directory for output files (default: same as input)
        pretty: Whether to format JSON nicely
        recursive: Whether to search recursively
    
    Returns:
        List of results for each conversion
    """
    
    # Find all CSV files matching the pattern
    if recursive:
        csv_files = list(Path('.').rglob(input_pattern))
    else:
        csv_files = glob.glob(input_pattern)
    
    if not csv_files:
        print(f"❌ No CSV files found matching pattern: {input_pattern}")
        return []
    
    print(f"📁 Found {len(csv_files)} CSV files to convert")
    
    # Create output directory if specified
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # Initialize converter
    converter = CSVToJSONConverter()
    results = []
    
    # Process each file
    for csv_file in tqdm(csv_files, desc="Converting files"):
        csv_path = Path(csv_file)
        
        # Determine output path
        if output_dir:
            json_file = Path(output_dir) / f"{csv_path.stem}.json"
        else:
            json_file = csv_path.with_suffix('.json')
        
        # Convert file
        result = converter.convert_with_pandas(
            csv_file=str(csv_path),
            json_file=str(json_file),
            delimiter='auto',
            encoding='auto',
            has_headers=True,
            pretty_print=pretty
        )
        
        result['csv_file'] = str(csv_path)
        result['json_file'] = str(json_file)
        results.append(result)
        
        # Print progress
        if result['status'] == 'success':
            print(f"✅ {csv_path.name} → {json_file.name} ({result['total_rows']} rows)")
        else:
            print(f"❌ {csv_path.name} → Failed: {result['error_message']}")
    
    return results


def print_summary(results):
    """Print a summary of batch conversion results."""
    successful = [r for r in results if r['status'] == 'success']
    failed = [r for r in results if r['status'] == 'error']
    
    print(f"\n{'='*60}")
    print("📊 BATCH CONVERSION SUMMARY")
    print(f"{'='*60}")
    print(f"✅ Successful conversions: {len(successful)}")
    print(f"❌ Failed conversions: {len(failed)}")
    
    if successful:
        total_rows = sum(r.get('total_rows', 0) for r in successful)
        print(f"📈 Total rows processed: {total_rows:,}")
    
    if failed:
        print(f"\n❌ Failed files:")
        for result in failed:
            print(f"  - {result['csv_file']}: {result['error_message']}")
    
    print(f"{'='*60}")


def main():
    """Command-line interface for batch conversion."""
    parser = argparse.ArgumentParser(
        description="Batch convert multiple CSV files to JSON",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python batch_converter.py "*.csv"
  python batch_converter.py "data/*.csv" --output-dir json_files
  python batch_converter.py "**/*.csv" --recursive --compact
        """
    )
    
    parser.add_argument('pattern', help='Glob pattern for CSV files (e.g., "*.csv")')
    parser.add_argument('--output-dir', '-o', help='Output directory for JSON files')
    parser.add_argument('--compact', action='store_true',
                       help='Compact JSON output (no pretty printing)')
    parser.add_argument('--recursive', '-r', action='store_true',
                       help='Search for files recursively')
    
    args = parser.parse_args()
    
    # Perform batch conversion
    results = batch_convert(
        input_pattern=args.pattern,
        output_dir=args.output_dir,
        pretty=not args.compact,
        recursive=args.recursive
    )
    
    # Print summary
    if results:
        print_summary(results)
    
    # Exit with error code if any conversions failed
    failed_count = len([r for r in results if r['status'] == 'error'])
    if failed_count > 0:
        exit(1)


if __name__ == "__main__":
    main()
