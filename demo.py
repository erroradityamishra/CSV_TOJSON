#!/usr/bin/env python3
"""
Demo script showing different usage examples of the CSV to JSON converter.
"""

import os
import subprocess
import sys


def run_converter(args, description):
    """Run the converter with given arguments and display results."""
    print(f"\n{'='*60}")
    print(f"Demo: {description}")
    print(f"{'='*60}")
    
    cmd = [
        "C:/Users/mishr/AppData/Local/Programs/Python/Python312/python.exe",
        "csv_to_json_converter.py"
    ] + args
    
    print(f"Command: {' '.join(cmd[1:])}")
    print("-" * 40)
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.getcwd())
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running command: {e}")
        return False


def create_test_files():
    """Create additional test files for demonstration."""
    
    # Create CSV with semicolon delimiter
    with open("data_semicolon.csv", "w", encoding="utf-8") as f:
        f.write("product;price;category;stock\n")
        f.write("Laptop;999.99;Electronics;25\n")
        f.write("Chair;89.50;Furniture;100\n")
        f.write("Book;15.99;Education;50\n")
    
    # Create CSV without headers
    with open("data_no_headers.csv", "w", encoding="utf-8") as f:
        f.write("Alice,30,Engineer,95000\n")
        f.write("Bob,25,Designer,75000\n")
        f.write("Carol,35,Manager,105000\n")
    
    # Create a larger CSV for chunked processing demo
    with open("large_data.csv", "w", encoding="utf-8") as f:
        f.write("id,name,department,salary,year\n")
        for i in range(1, 1001):
            f.write(f"{i},Employee{i},Dept{i%10},{50000 + (i*100)},{2020 + (i%5)}\n")
    
    print("✅ Test files created:")
    print("  - data_semicolon.csv (semicolon delimiter)")
    print("  - data_no_headers.csv (no header row)")
    print("  - large_data.csv (1000 rows for chunked processing)")


def main():
    """Run demonstration of various converter features."""
    
    print("🚀 CSV to JSON Converter - Feature Demonstration")
    print("=" * 60)
    
    # Create test files
    create_test_files()
    
    # Demo 1: Basic conversion with pretty printing
    run_converter(
        ["sample_data.csv", "demo1_basic.json", "--pretty"],
        "Basic conversion with pretty printing"
    )
    
    # Demo 2: Custom delimiter (semicolon)
    run_converter(
        ["data_semicolon.csv", "demo2_semicolon.json", "--delimiter", ";", "--pretty"],
        "Custom delimiter (semicolon)"
    )
    
    # Demo 3: CSV without headers
    run_converter(
        ["data_no_headers.csv", "demo3_no_headers.json", "--no-headers", "--pretty"],
        "CSV file without headers"
    )
    
    # Demo 4: Large file with chunked processing
    run_converter(
        ["large_data.csv", "demo4_chunked.json", "--chunk-size", "100", "--pretty"],
        "Large file with chunked processing (chunk size: 100)"
    )
    
    # Demo 5: Basic CSV module (without pandas)
    run_converter(
        ["sample_data.csv", "demo5_basic_module.json", "--basic", "--pretty"],
        "Using basic CSV module (no pandas)"
    )
    
    # Demo 6: Auto-detection features
    run_converter(
        ["sample_data.csv", "demo6_auto.json", "--delimiter", "auto", "--encoding", "auto", "--pretty"],
        "Auto-detection of delimiter and encoding"
    )
    
    print(f"\n{'='*60}")
    print("🎉 All demonstrations completed!")
    print("📁 Generated JSON files:")
    for file in os.listdir("."):
        if file.startswith("demo") and file.endswith(".json"):
            print(f"  - {file}")
    print("=" * 60)


if __name__ == "__main__":
    main()
