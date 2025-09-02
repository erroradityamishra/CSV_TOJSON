# CSV to JSON Converter - Complete Usage Guide

## 📋 Overview

This comprehensive CSV to JSON converter provides multiple ways to convert CSV files to JSON format with advanced features and flexibility.

## 🚀 Quick Start

### Method 1: Simple Converter (Recommended for beginners)
```bash
python simple_converter.py sample_data.csv
```

### Method 2: Advanced Converter (Full featured)
```bash
python csv_to_json_converter.py sample_data.csv output.json --pretty
```

### Method 3: Batch Processing (Multiple files)
```bash
python batch_converter.py "*.csv" --output-dir json_output
```

## 📁 Available Scripts

| Script | Purpose | Best For |
|--------|---------|----------|
| `simple_converter.py` | Basic conversion with auto-detection | Beginners, quick conversions |
| `csv_to_json_converter.py` | Full-featured converter | Advanced users, custom requirements |
| `batch_converter.py` | Process multiple files at once | Bulk processing |
| `demo.py` | Demonstration of all features | Learning and testing |

## 🔧 Installation & Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test the installation:**
   ```bash
   python simple_converter.py sample_data.csv
   ```

## 📖 Detailed Usage Examples

### Basic Conversions

#### Convert with auto-detection
```bash
python simple_converter.py data.csv
# Output: data.json (auto-generated name)
```

#### Specify output file
```bash
python simple_converter.py data.csv result.json
```

#### Compact JSON output
```bash
python simple_converter.py data.csv --compact
```

### Advanced Conversions

#### Custom delimiter and encoding
```bash
python csv_to_json_converter.py data.csv output.json --delimiter ";" --encoding utf-16 --pretty
```

#### CSV without headers
```bash
python csv_to_json_converter.py data.csv output.json --no-headers --pretty
```

#### Large file processing with chunks
```bash
python csv_to_json_converter.py large_file.csv output.json --chunk-size 1000 --pretty
```

#### Use basic CSV module (no pandas)
```bash
python csv_to_json_converter.py data.csv output.json --basic --pretty
```

### Batch Processing

#### Convert all CSV files in current directory
```bash
python batch_converter.py "*.csv"
```

#### Convert with custom output directory
```bash
python batch_converter.py "*.csv" --output-dir json_files
```

#### Recursive search and compact output
```bash
python batch_converter.py "**/*.csv" --recursive --compact
```

## 🎯 Feature Comparison

| Feature | Simple | Advanced | Batch |
|---------|--------|----------|-------|
| Auto-detection | ✅ | ✅ | ✅ |
| Custom delimiters | ❌ | ✅ | ✅ |
| Custom encoding | ❌ | ✅ | ✅ |
| No headers support | ❌ | ✅ | ✅ |
| Chunked processing | ❌ | ✅ | ✅ |
| Progress tracking | ❌ | ✅ | ✅ |
| Multiple files | ❌ | ❌ | ✅ |
| Error handling | ✅ | ✅ | ✅ |

## 🔍 Troubleshooting

### Common Issues

1. **Module not found errors:**
   ```bash
   pip install pandas tqdm chardet six python-dateutil
   ```

2. **Encoding issues:**
   ```bash
   python csv_to_json_converter.py data.csv output.json --encoding utf-8
   ```

3. **Large file memory issues:**
   ```bash
   python csv_to_json_converter.py large.csv output.json --chunk-size 500
   ```

4. **Permission errors:**
   - Ensure you have write permissions to the output directory
   - Try running with administrator privileges if needed

### Error Codes

- `0`: Success
- `1`: General error (file not found, permission denied, etc.)
- `2`: Invalid arguments

## 📊 Performance Guidelines

| File Size | Recommended Method | Options |
|-----------|-------------------|---------|
| < 10 MB | Simple converter | Default settings |
| 10-100 MB | Advanced converter | `--chunk-size 1000` |
| > 100 MB | Advanced converter | `--chunk-size 500` |
| Multiple files | Batch converter | `--output-dir results` |

## 🎭 Demo Script

Run the demo to see all features in action:
```bash
python demo.py
```

This will:
- Create sample CSV files with different formats
- Demonstrate all conversion options
- Show performance with large files
- Generate multiple JSON outputs for comparison

## 📝 Sample Data Format

The converter works with any standard CSV format:

```csv
name,age,city,salary
John Doe,28,New York,75000
Jane Smith,32,Los Angeles,82000
```

Converts to:

```json
[
  {
    "name": "John Doe",
    "age": "28", 
    "city": "New York",
    "salary": "75000"
  },
  {
    "name": "Jane Smith",
    "age": "32",
    "city": "Los Angeles", 
    "salary": "82000"
  }
]
```

## 🚀 Integration Examples

### Use as Python module
```python
from csv_to_json_converter import CSVToJSONConverter

converter = CSVToJSONConverter()
result = converter.convert_with_pandas(
    csv_file="data.csv",
    json_file="output.json",
    pretty_print=True
)

if result['status'] == 'success':
    print(f"Converted {result['total_rows']} rows successfully!")
```

### Command-line automation
```bash
# Windows batch file
for %%f in (*.csv) do (
    python simple_converter.py "%%f"
)

# Linux/Mac shell script
for file in *.csv; do
    python simple_converter.py "$file"
done
```

## 📋 Best Practices

1. **Always backup original files** before processing
2. **Test with small files** first to verify settings
3. **Use chunked processing** for files > 50MB
4. **Specify encoding explicitly** for non-UTF-8 files
5. **Use batch processing** for multiple files
6. **Monitor memory usage** with very large files

## 🎉 Success Tips

- Start with `simple_converter.py` for basic needs
- Use `demo.py` to understand all features
- Check the generated JSON files to verify output format
- Use `--pretty` for human-readable JSON during development
- Use `--compact` for production/storage efficiency
