# 🔄 CSV ↔ JSON Converter & AI Visualizer

A comprehensive web-based tool that converts between CSV and JSON formats with AI-powered data analysis and intelligent visualization generation.

![CSV JSON Converter](https://img.shields.io/badge/CSV-↔-JSON-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.12+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red?style=flat-square&logo=streamlit)
![AI Powered](https://img.shields.io/badge/AI-Powered-green?style=flat-square&logo=openai)

## ✨ Features

🔄 **Bidirectional Conversion**
- CSV to JSON with pretty printing
- JSON to CSV for large datasets
- Auto-detection of delimiters and encoding

🧠 **AI-Powered Analysis**
- Intelligent relationship detection
- Automatic data type classification
- Statistical correlation analysis

🎨 **Smart Visualizations**
- Generates up to 3 most important charts
- Interactive Plotly visualizations
- Multiple chart types (scatter, box, heatmap, time series)

🌐 **Modern Web Interface**
- Streamlit-powered responsive UI
- Drag & drop file upload
- Real-time data preview

## 🚀 Quick Start

### Web Application (Recommended)
```bash
# Install dependencies
pip install -r requirements.txt

# Launch web app
python launch_web_app.py
```
Open browser at `http://localhost:8501`

### Command Line Interface
```bash
# Simple conversion
python simple_converter.py data.csv

# Advanced conversion
python csv_to_json_converter.py data.csv output.json --pretty

# Batch processing
python batch_converter.py "*.csv" --output-dir results
```

## 📊 AI Visualization Logic

The AI system intelligently analyzes your data and generates visualizations based on:

1. **Correlation Analysis** - Shows relationships between numerical variables
2. **Distribution Analysis** - Displays data patterns and distributions  
3. **Categorical Analysis** - Box plots for categorical vs numerical data
4. **Time Series** - Temporal trends when date columns are detected
5. **Multi-dimensional Analysis** - PCA for complex datasets

**Smart Detection:** If no meaningful relationships are found, displays "Unable to generate meaningful visualizations"

## 🎯 Example Use Cases

- **Business Analytics:** Sales performance, customer segmentation
- **Data Science:** Exploratory data analysis, feature relationships
- **Research:** Dataset format conversion, statistical analysis
- **Education:** Teaching data concepts with visual examples

## 📁 Project Structure

```
├── streamlit_app.py              # Main web application
├── csv_to_json_converter.py      # Advanced CLI converter
├── simple_converter.py           # Basic CLI converter
├── batch_converter.py            # Multi-file processor
├── launch_web_app.py             # Quick launcher
├── requirements.txt              # Dependencies
└── sample_data*.csv              # Test datasets
```

## 🛠️ Technical Stack

- **Backend:** Python 3.12+, Pandas, SciPy, Scikit-learn
- **Frontend:** Streamlit, Plotly, HTML/CSS
- **AI/ML:** Statistical analysis, correlation detection, PCA
- **Data Processing:** Efficient chunked processing for large files

## 📈 Performance

| File Size | Processing Time | Memory Usage |
|-----------|----------------|---------------|
| < 10MB    | < 1 second     | < 10MB       |
| 10-100MB  | 1-10 seconds   | 10-100MB     |
| > 100MB   | Chunked mode   | Optimized    |

## 🔧 Installation

```bash
git clone https://github.com/yourusername/csv-json-converter.git
cd csv-json-converter
pip install -r requirements.txt
```

## 📝 Requirements

```
pandas>=2.0.0
streamlit>=1.28.0
plotly>=5.15.0
scikit-learn>=1.3.0
scipy>=1.11.0
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/csv-json-converter&type=Date)](https://star-history.com/#yourusername/csv-json-converter&Date)

---

**Made with ❤️ using Python, Streamlit, and AI**
