# 🔄 CSV ↔ JSON Converter & AI Visualizer Web App

A comprehensive web-based tool built with Streamlit for converting between CSV and JSON formats, with AI-powered data analysis and intelligent visualization generation.

## 🌟 Features

### 🔄 **Bidirectional Conversion**
- **CSV to JSON**: Convert CSV files to JSON with pretty printing options
- **JSON to CSV**: Handle large JSON datasets and convert to CSV format
- **Auto-detection**: Automatic delimiter and encoding detection
- **Large file support**: Efficient processing of big datasets

### 🧠 **AI-Powered Analysis**
- **Smart relationship detection**: Automatically identifies data patterns
- **Data type analysis**: Categorizes columns (numerical, categorical, datetime, text)
- **Correlation analysis**: Finds significant relationships between variables
- **Statistical insights**: Provides meaningful data summaries

### 🎨 **Intelligent Visualizations**
- **Priority-based generation**: Creates up to 3 most important visualizations
- **Multiple chart types**: Scatter plots, box plots, histograms, heatmaps, time series
- **Interactive plots**: Powered by Plotly for rich user interaction
- **Automatic insights**: Each visualization includes explanatory descriptions

### 📊 **Visualization Types**
1. **Correlation Analysis**: Shows relationships between numerical variables
2. **Distribution Analysis**: Displays data distribution patterns
3. **Categorical Analysis**: Box plots and bar charts for categorical data
4. **Time Series Analysis**: Temporal trend visualization
5. **Correlation Heatmaps**: Multi-variable correlation matrices
6. **PCA Analysis**: Dimensionality reduction for complex datasets

## 🚀 Quick Start

### 1. Installation
```bash
# Install dependencies
pip install -r requirements.txt
```

### 2. Launch the Web App
```bash
# Method 1: Using the launcher
python launch_web_app.py

# Method 2: Direct Streamlit command
streamlit run streamlit_app.py
```

### 3. Access the App
Open your browser and go to: `http://localhost:8501`

## 📱 User Interface

### 🧭 **Navigation Modes**
1. **📊 CSV to JSON + AI Visualization**: Full conversion with AI analysis
2. **📁 JSON to CSV Converter**: Reverse conversion for large datasets
3. **🔍 Data Analysis Only**: Analysis and visualization without conversion

### 🎯 **Main Features**

#### CSV to JSON Mode
- Upload CSV files via drag & drop
- Preview data before conversion
- Choose pretty print or compact JSON
- Download converted JSON files
- Get AI-generated visualizations

#### JSON to CSV Mode
- Upload JSON files or paste JSON text
- Handle arrays of objects or single objects
- Preview converted tabular data
- Download CSV files
- Support for complex nested structures

#### Analysis Only Mode
- Upload CSV for analysis without conversion
- Get comprehensive data insights
- Generate intelligent visualizations
- Export analysis results

## 🤖 AI Logic & Intelligence

### **Relationship Detection Algorithm**
The AI system uses a sophisticated multi-step process:

1. **Data Type Classification**
   - Numerical: Continuous and discrete numbers
   - Categorical: Limited unique values (< 50% of rows)
   - DateTime: Temporal data detection
   - Text: Unstructured text content

2. **Relationship Analysis**
   - **Numerical correlations**: Pearson correlation > 0.1
   - **Categorical associations**: Chi-square tests for independence
   - **Time series patterns**: Temporal trend detection
   - **Interaction effects**: Cross-variable relationships

3. **Visualization Prioritization**
   ```
   Priority 1: Strong correlations (|r| > 0.4)
   Priority 2: Categorical-numerical relationships
   Priority 3: Distribution analysis
   Priority 4: Time series trends
   Priority 5: Multi-dimensional analysis (PCA)
   Priority 6: Correlation heatmaps
   ```

### **Intelligence Features**
- **Adaptive visualization**: Chooses best chart type for data structure
- **Statistical validation**: Only shows significant relationships
- **Error handling**: Graceful failure with informative messages
- **Performance optimization**: Efficient processing for large datasets

## 📊 Sample Data

### Test Files Included:
1. **`sample_data.csv`**: Basic employee data
2. **`sample_data_with_relationships.csv`**: Product sales with correlations
3. **`customer_data_relationships.csv`**: Customer analytics with strong patterns

### Expected Relationships:
- **Price vs Sales Volume**: Negative correlation
- **Customer Age vs Income**: Positive correlation
- **Education vs Satisfaction**: Multi-level relationship
- **Product Category vs Performance**: Categorical analysis

## 🎨 Visualization Examples

### 1. **Correlation Analysis**
```
Shows: Scatter plot with trend line
When: Numerical variables with |correlation| > 0.1
Example: Price vs Sales Volume (r = -0.65)
```

### 2. **Distribution Analysis**
```
Shows: Overlapping histograms
When: Multiple numerical variables present
Example: Age, Income, Spending Score distributions
```

### 3. **Categorical Analysis**
```
Shows: Box plots or bar charts
When: Categorical + Numerical variables
Example: Education Level vs Average Income
```

### 4. **Time Series**
```
Shows: Line plot with temporal trends
When: DateTime + Numerical variables
Example: Sales Volume over Launch Date
```

## 🛠️ Technical Architecture

### **Backend Components**
- **DataRelationshipAnalyzer**: Core analysis engine
- **AIVisualizationGenerator**: Intelligent chart creation
- **Conversion utilities**: CSV ↔ JSON transformation
- **Statistical processors**: Correlation and significance testing

### **Frontend Features**
- **Streamlit interface**: Modern, responsive web UI
- **Interactive charts**: Plotly-powered visualizations
- **File handling**: Drag & drop upload/download
- **Progress tracking**: Real-time processing feedback

### **Performance Optimizations**
- **Lazy loading**: On-demand data processing
- **Memory management**: Efficient DataFrame operations
- **Caching**: Streamlit caching for repeated operations
- **Error boundaries**: Robust error handling

## 🔧 Advanced Configuration

### **Customization Options**
```python
# Relationship detection thresholds
numerical_threshold = 0.1      # Minimum correlation
categorical_threshold = 3      # Min categories for analysis
sample_size = 10000           # Max rows for analysis

# Visualization settings
max_visualizations = 3        # Maximum charts generated
color_palette = "Set3"        # Plotly color scheme
chart_height = 500           # Standard chart height
```

### **API Integration Ready**
The codebase is structured for easy API integration:
```python
from streamlit_app import DataRelationshipAnalyzer, AIVisualizationGenerator

# Use as standalone modules
analyzer = DataRelationshipAnalyzer()
generator = AIVisualizationGenerator()
```

## 📈 Performance Benchmarks

| Dataset Size | Processing Time | Memory Usage | Visualizations |
|--------------|----------------|---------------|----------------|
| < 1K rows    | < 1 second     | < 10 MB      | All types     |
| 1K-10K rows  | 1-3 seconds    | 10-50 MB     | All types     |
| 10K-100K rows| 3-10 seconds   | 50-200 MB    | Optimized     |
| > 100K rows  | 10+ seconds    | 200+ MB      | Sampled       |

## 🚨 Troubleshooting

### **Common Issues**
1. **Module not found**: `pip install -r requirements.txt`
2. **Port already in use**: Change port in launch command
3. **Memory issues**: Use smaller datasets or increase system RAM
4. **Slow processing**: Enable data sampling for large files

### **Browser Compatibility**
- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

## 🎯 Use Cases

### **Business Analytics**
- Sales performance analysis
- Customer segmentation insights
- Product relationship mapping
- Market trend visualization

### **Data Science**
- Exploratory data analysis (EDA)
- Feature relationship discovery
- Dataset format conversion
- Quick visualization prototyping

### **Education & Research**
- Teaching data analysis concepts
- Research data preparation
- Statistical relationship exploration
- Interactive data presentation

## 🔮 Future Enhancements

### **Planned Features**
- 🤖 OpenAI/Anthropic integration for natural language insights
- 📊 More chart types (3D plots, network graphs, sankey diagrams)
- 🔍 Advanced statistical tests (ANOVA, regression analysis)
- 💾 Database connectivity (SQL, MongoDB, etc.)
- 📱 Mobile-responsive design improvements
- 🎨 Custom theming and branding options

### **AI Improvements**
- Natural language data descriptions
- Automated insight generation
- Predictive modeling suggestions
- Anomaly detection and highlighting

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or create issues for bugs and feature requests.

---

**Built with ❤️ using Streamlit, Plotly, and advanced data science libraries.**
