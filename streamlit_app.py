import streamlit as st
import pandas as pd
import json
import io
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy.stats import pearsonr, spearmanr
from sklearn.preprocessing import LabelEncoder
from sklearn.decomposition import PCA
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="CSV ↔ JSON Converter & AI Visualizer",
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    
    .feature-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }
    
    .error-box {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
        margin: 1rem 0;
    }
    
    .info-box {
        background-color: #d1ecf1;
        color: #0c5460;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #bee5eb;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

class DataRelationshipAnalyzer:
    """Analyze data relationships and determine visualization potential."""
    
    def __init__(self):
        self.numerical_threshold = 0.1  # Minimum correlation for relationship
        self.categorical_threshold = 3   # Minimum unique values for meaningful analysis
    
    def analyze_data_types(self, df):
        """Analyze data types and identify column categories."""
        analysis = {
            'numerical': [],
            'categorical': [],
            'datetime': [],
            'text': [],
            'total_rows': len(df),
            'total_columns': len(df.columns)
        }
        
        for col in df.columns:
            # Try to convert to numeric
            numeric_col = pd.to_numeric(df[col], errors='coerce')
            if not numeric_col.isna().all() and numeric_col.notna().sum() > len(df) * 0.5:
                analysis['numerical'].append(col)
            # Check for datetime
            elif self._is_datetime_column(df[col]):
                analysis['datetime'].append(col)
            # Check if categorical (limited unique values)
            elif df[col].nunique() < len(df) * 0.5 and df[col].nunique() > 1:
                analysis['categorical'].append(col)
            else:
                analysis['text'].append(col)
        
        return analysis
    
    def _is_datetime_column(self, series):
        """Check if a series contains datetime data."""
        try:
            pd.to_datetime(series.head(100), errors='coerce')
            return True
        except:
            return False
    
    def find_relationships(self, df, analysis):
        """Find meaningful relationships in the data."""
        relationships = {
            'numerical_correlations': [],
            'categorical_associations': [],
            'time_series': [],
            'has_relationships': False,
            'visualization_potential': 'none'
        }
        
        # Numerical correlations
        if len(analysis['numerical']) >= 2:
            numerical_df = df[analysis['numerical']].apply(pd.to_numeric, errors='coerce')
            corr_matrix = numerical_df.corr()
            
            for i, col1 in enumerate(analysis['numerical']):
                for j, col2 in enumerate(analysis['numerical']):
                    if i < j:  # Avoid duplicates and self-correlation
                        correlation = corr_matrix.loc[col1, col2]
                        if abs(correlation) > self.numerical_threshold:
                            relationships['numerical_correlations'].append({
                                'col1': col1,
                                'col2': col2,
                                'correlation': correlation,
                                'strength': self._get_correlation_strength(correlation)
                            })
        
        # Categorical associations
        if len(analysis['categorical']) >= 1 and len(analysis['numerical']) >= 1:
            for cat_col in analysis['categorical']:
                for num_col in analysis['numerical']:
                    if df[cat_col].nunique() >= 2 and df[cat_col].nunique() <= 20:
                        relationships['categorical_associations'].append({
                            'categorical': cat_col,
                            'numerical': num_col,
                            'unique_categories': df[cat_col].nunique()
                        })
        
        # Time series potential
        if len(analysis['datetime']) >= 1 and len(analysis['numerical']) >= 1:
            for dt_col in analysis['datetime']:
                for num_col in analysis['numerical']:
                    relationships['time_series'].append({
                        'date_column': dt_col,
                        'value_column': num_col
                    })
        
        # Determine overall relationship potential
        total_relationships = (len(relationships['numerical_correlations']) + 
                             len(relationships['categorical_associations']) + 
                             len(relationships['time_series']))
        
        if total_relationships > 0:
            relationships['has_relationships'] = True
            if total_relationships >= 3:
                relationships['visualization_potential'] = 'high'
            elif total_relationships >= 2:
                relationships['visualization_potential'] = 'medium'
            else:
                relationships['visualization_potential'] = 'low'
        
        return relationships
    
    def _get_correlation_strength(self, correlation):
        """Categorize correlation strength."""
        abs_corr = abs(correlation)
        if abs_corr >= 0.7:
            return 'strong'
        elif abs_corr >= 0.4:
            return 'moderate'
        elif abs_corr >= 0.1:
            return 'weak'
        else:
            return 'very_weak'

class AIVisualizationGenerator:
    """Generate intelligent visualizations based on data relationships."""
    
    def __init__(self):
        self.color_palette = px.colors.qualitative.Set3
    
    def generate_visualizations(self, df, analysis, relationships):
        """Generate up to 3 most important visualizations."""
        visualizations = []
        
        if not relationships['has_relationships']:
            return None, "Unable to generate meaningful visualizations - no significant relationships found in the data."
        
        # Priority 1: Strong numerical correlations
        if relationships['numerical_correlations']:
            strong_corr = [r for r in relationships['numerical_correlations'] 
                          if r['strength'] in ['strong', 'moderate']]
            if strong_corr:
                viz = self._create_correlation_plot(df, strong_corr[0])
                if viz:
                    visualizations.append(viz)
        
        # Priority 2: Categorical vs Numerical relationships
        if relationships['categorical_associations'] and len(visualizations) < 3:
            viz = self._create_categorical_plot(df, relationships['categorical_associations'][0])
            if viz:
                visualizations.append(viz)
        
        # Priority 3: Distribution analysis for numerical data
        if analysis['numerical'] and len(visualizations) < 3:
            viz = self._create_distribution_plot(df, analysis['numerical'])
            if viz:
                visualizations.append(viz)
        
        # Priority 4: Time series if available
        if relationships['time_series'] and len(visualizations) < 3:
            viz = self._create_time_series_plot(df, relationships['time_series'][0])
            if viz:
                visualizations.append(viz)
        
        # Priority 5: Correlation heatmap if multiple numerical columns
        if len(analysis['numerical']) >= 3 and len(visualizations) < 3:
            viz = self._create_correlation_heatmap(df, analysis['numerical'])
            if viz:
                visualizations.append(viz)
        
        # Priority 6: PCA analysis for high-dimensional data
        if len(analysis['numerical']) >= 4 and len(visualizations) < 3:
            viz = self._create_pca_plot(df, analysis['numerical'])
            if viz:
                visualizations.append(viz)
        
        return visualizations[:3], None  # Return max 3 visualizations
    
    def _create_correlation_plot(self, df, correlation_info):
        """Create scatter plot for correlated variables."""
        try:
            col1, col2 = correlation_info['col1'], correlation_info['col2']
            
            # Convert to numeric
            x_data = pd.to_numeric(df[col1], errors='coerce').dropna()
            y_data = pd.to_numeric(df[col2], errors='coerce').dropna()
            
            # Create aligned data
            common_index = x_data.index.intersection(y_data.index)
            x_aligned = x_data[common_index]
            y_aligned = y_data[common_index]
            
            fig = px.scatter(
                x=x_aligned, 
                y=y_aligned,
                title=f"Correlation Analysis: {col1} vs {col2}<br>Correlation: {correlation_info['correlation']:.3f} ({correlation_info['strength']})",
                labels={'x': col1, 'y': col2},
                trendline="ols"
            )
            
            fig.update_layout(
                height=500,
                showlegend=False,
                title_x=0.5
            )
            
            return {
                'title': f"📊 Correlation: {col1} vs {col2}",
                'description': f"Shows {correlation_info['strength']} correlation ({correlation_info['correlation']:.3f}) between {col1} and {col2}",
                'figure': fig,
                'type': 'correlation'
            }
        except Exception as e:
            st.error(f"Error creating correlation plot: {e}")
            return None
    
    def _create_categorical_plot(self, df, association_info):
        """Create box plot or bar plot for categorical vs numerical."""
        try:
            cat_col = association_info['categorical']
            num_col = association_info['numerical']
            
            # Convert numerical column
            df_clean = df.copy()
            df_clean[num_col] = pd.to_numeric(df_clean[num_col], errors='coerce')
            df_clean = df_clean.dropna(subset=[cat_col, num_col])
            
            if len(df_clean) == 0:
                return None
            
            # Choose visualization based on number of categories
            if df_clean[cat_col].nunique() <= 10:
                fig = px.box(
                    df_clean, 
                    x=cat_col, 
                    y=num_col,
                    title=f"Distribution of {num_col} by {cat_col}",
                    color=cat_col
                )
                plot_type = "Box Plot"
            else:
                # For many categories, use bar plot of means
                grouped = df_clean.groupby(cat_col)[num_col].mean().reset_index()
                fig = px.bar(
                    grouped, 
                    x=cat_col, 
                    y=num_col,
                    title=f"Average {num_col} by {cat_col}"
                )
                plot_type = "Bar Plot"
            
            fig.update_layout(
                height=500,
                title_x=0.5,
                xaxis_tickangle=-45
            )
            
            return {
                'title': f"📊 {plot_type}: {cat_col} vs {num_col}",
                'description': f"Shows how {num_col} varies across different {cat_col} categories",
                'figure': fig,
                'type': 'categorical'
            }
        except Exception as e:
            st.error(f"Error creating categorical plot: {e}")
            return None
    
    def _create_distribution_plot(self, df, numerical_cols):
        """Create distribution analysis for numerical columns."""
        try:
            # Select up to 3 most interesting numerical columns
            selected_cols = numerical_cols[:3]
            
            fig = go.Figure()
            
            for i, col in enumerate(selected_cols):
                data = pd.to_numeric(df[col], errors='coerce').dropna()
                
                if len(data) > 0:
                    fig.add_trace(go.Histogram(
                        x=data,
                        name=col,
                        opacity=0.7,
                        nbinsx=30
                    ))
            
            fig.update_layout(
                title="Distribution Analysis of Numerical Variables",
                xaxis_title="Value",
                yaxis_title="Frequency",
                height=500,
                title_x=0.5,
                barmode='overlay'
            )
            
            return {
                'title': "📊 Distribution Analysis",
                'description': f"Shows the distribution patterns of {len(selected_cols)} numerical variables",
                'figure': fig,
                'type': 'distribution'
            }
        except Exception as e:
            st.error(f"Error creating distribution plot: {e}")
            return None
    
    def _create_time_series_plot(self, df, time_series_info):
        """Create time series visualization."""
        try:
            date_col = time_series_info['date_column']
            value_col = time_series_info['value_column']
            
            df_clean = df.copy()
            df_clean[date_col] = pd.to_datetime(df_clean[date_col], errors='coerce')
            df_clean[value_col] = pd.to_numeric(df_clean[value_col], errors='coerce')
            df_clean = df_clean.dropna(subset=[date_col, value_col])
            
            if len(df_clean) == 0:
                return None
            
            df_clean = df_clean.sort_values(date_col)
            
            fig = px.line(
                df_clean,
                x=date_col,
                y=value_col,
                title=f"Time Series: {value_col} over {date_col}"
            )
            
            fig.update_layout(
                height=500,
                title_x=0.5
            )
            
            return {
                'title': f"📊 Time Series: {value_col}",
                'description': f"Shows the trend of {value_col} over time ({date_col})",
                'figure': fig,
                'type': 'time_series'
            }
        except Exception as e:
            st.error(f"Error creating time series plot: {e}")
            return None
    
    def _create_correlation_heatmap(self, df, numerical_cols):
        """Create correlation heatmap for multiple numerical variables."""
        try:
            numerical_df = df[numerical_cols].apply(pd.to_numeric, errors='coerce')
            corr_matrix = numerical_df.corr()
            
            fig = px.imshow(
                corr_matrix,
                title="Correlation Heatmap of Numerical Variables",
                color_continuous_scale="RdBu_r",
                aspect="auto"
            )
            
            fig.update_layout(
                height=500,
                title_x=0.5
            )
            
            return {
                'title': "📊 Correlation Heatmap",
                'description': f"Shows correlations between all {len(numerical_cols)} numerical variables",
                'figure': fig,
                'type': 'heatmap'
            }
        except Exception as e:
            st.error(f"Error creating correlation heatmap: {e}")
            return None
    
    def _create_pca_plot(self, df, numerical_cols):
        """Create PCA visualization for high-dimensional data."""
        try:
            numerical_df = df[numerical_cols].apply(pd.to_numeric, errors='coerce').dropna()
            
            if len(numerical_df) < 3:
                return None
            
            # Standardize the data
            from sklearn.preprocessing import StandardScaler
            scaler = StandardScaler()
            scaled_data = scaler.fit_transform(numerical_df)
            
            # Apply PCA
            pca = PCA(n_components=2)
            pca_result = pca.fit_transform(scaled_data)
            
            fig = px.scatter(
                x=pca_result[:, 0],
                y=pca_result[:, 1],
                title=f"PCA Analysis - Explained Variance: {sum(pca.explained_variance_ratio_):.2%}"
            )
            
            fig.update_layout(
                height=500,
                title_x=0.5,
                xaxis_title=f"PC1 ({pca.explained_variance_ratio_[0]:.2%})",
                yaxis_title=f"PC2 ({pca.explained_variance_ratio_[1]:.2%})"
            )
            
            return {
                'title': "📊 PCA Analysis",
                'description': f"Principal Component Analysis reducing {len(numerical_cols)} dimensions to 2D",
                'figure': fig,
                'type': 'pca'
            }
        except Exception as e:
            st.error(f"Error creating PCA plot: {e}")
            return None

def csv_to_json_converter(df, pretty_print=True):
    """Convert DataFrame to JSON."""
    try:
        json_data = df.to_dict('records')
        if pretty_print:
            return json.dumps(json_data, indent=2, ensure_ascii=False)
        else:
            return json.dumps(json_data, ensure_ascii=False)
    except Exception as e:
        return f"Error converting to JSON: {str(e)}"

def json_to_csv_converter(json_text):
    """Convert JSON text to DataFrame."""
    try:
        data = json.loads(json_text)
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, dict):
            df = pd.DataFrame([data])
        else:
            raise ValueError("JSON must be a list of objects or a single object")
        return df, None
    except Exception as e:
        return None, f"Error converting JSON to CSV: {str(e)}"

def main():
    # Header
    st.markdown('<h1 class="main-header">🔄 CSV ↔ JSON Converter & AI Visualizer</h1>', unsafe_allow_html=True)
    
    # Sidebar for navigation
    st.sidebar.title("🧭 Navigation")
    mode = st.sidebar.selectbox(
        "Choose Operation:",
        ["📊 CSV to JSON + AI Visualization", "📁 JSON to CSV Converter", "🔍 Data Analysis Only"]
    )
    
    # Main content based on mode
    if mode == "📊 CSV to JSON + AI Visualization":
        csv_to_json_with_ai()
    elif mode == "📁 JSON to CSV Converter":
        json_to_csv_interface()
    else:
        data_analysis_only()

def csv_to_json_with_ai():
    st.header("📊 CSV to JSON Conversion with AI Visualization")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.subheader("📁 Upload CSV File")
        
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type="csv",
            help="Upload your CSV file to convert to JSON and generate AI visualizations"
        )
        
        if uploaded_file is not None:
            try:
                # Read CSV
                df = pd.read_csv(uploaded_file)
                
                st.success(f"✅ File loaded successfully!")
                st.info(f"📊 Shape: {df.shape[0]} rows × {df.shape[1]} columns")
                
                # Display first few rows
                st.subheader("🔍 Data Preview")
                st.dataframe(df.head(), use_container_width=True)
                
                # Conversion options
                st.subheader("⚙️ Conversion Options")
                pretty_print = st.checkbox("Pretty print JSON", value=True)
                
                # Convert to JSON
                json_output = csv_to_json_converter(df, pretty_print)
                
                # Download button for JSON
                st.download_button(
                    label="📥 Download JSON",
                    data=json_output,
                    file_name=f"{uploaded_file.name.split('.')[0]}.json",
                    mime="application/json"
                )
                
                st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ Error reading CSV file: {str(e)}")
                return
    
    with col2:
        if uploaded_file is not None:
            st.markdown('<div class="feature-box">', unsafe_allow_html=True)
            st.subheader("🧠 AI Data Analysis & Visualization")
            
            # Analyze data
            with st.spinner("🔍 Analyzing data relationships..."):
                analyzer = DataRelationshipAnalyzer()
                analysis = analyzer.analyze_data_types(df)
                relationships = analyzer.find_relationships(df, analysis)
            
            # Display analysis results
            st.subheader("📈 Data Analysis Results")
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("📊 Numerical Columns", len(analysis['numerical']))
            with col_b:
                st.metric("🏷️ Categorical Columns", len(analysis['categorical']))
            with col_c:
                st.metric("📅 DateTime Columns", len(analysis['datetime']))
            
            # Show relationships
            if relationships['has_relationships']:
                st.success(f"✅ Relationships found! Visualization potential: {relationships['visualization_potential'].upper()}")
                
                if relationships['numerical_correlations']:
                    st.write("🔗 **Numerical Correlations:**")
                    for corr in relationships['numerical_correlations'][:3]:
                        st.write(f"   • {corr['col1']} ↔ {corr['col2']}: {corr['correlation']:.3f} ({corr['strength']})")
                
                if relationships['categorical_associations']:
                    st.write("🏷️ **Categorical Associations:**")
                    for assoc in relationships['categorical_associations'][:3]:
                        st.write(f"   • {assoc['categorical']} → {assoc['numerical']}")
            
            else:
                st.warning("⚠️ Unable to generate meaningful visualizations - no significant relationships found")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    # AI Visualizations
    if uploaded_file is not None and relationships['has_relationships']:
        st.header("🎨 AI-Generated Visualizations")
        
        with st.spinner("🎨 Generating AI visualizations..."):
            viz_generator = AIVisualizationGenerator()
            visualizations, error = viz_generator.generate_visualizations(df, analysis, relationships)
        
        if error:
            st.error(f"❌ {error}")
        elif visualizations:
            st.success(f"✅ Generated {len(visualizations)} intelligent visualizations!")
            
            # Display visualizations in tabs
            if len(visualizations) == 1:
                st.plotly_chart(visualizations[0]['figure'], use_container_width=True)
                st.info(f"ℹ️ {visualizations[0]['description']}")
            else:
                tabs = st.tabs([viz['title'] for viz in visualizations])
                
                for i, (tab, viz) in enumerate(zip(tabs, visualizations)):
                    with tab:
                        st.plotly_chart(viz['figure'], use_container_width=True)
                        st.info(f"ℹ️ {viz['description']}")
        else:
            st.warning("⚠️ Unable to generate visualizations from the available data relationships")

def json_to_csv_interface():
    st.header("📁 JSON to CSV Converter")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.subheader("📝 Input JSON Data")
        
        input_method = st.radio(
            "Choose input method:",
            ["📁 Upload JSON file", "✏️ Paste JSON text"]
        )
        
        json_data = None
        
        if input_method == "📁 Upload JSON file":
            uploaded_json = st.file_uploader(
                "Choose a JSON file",
                type="json",
                help="Upload your JSON file to convert to CSV"
            )
            
            if uploaded_json is not None:
                try:
                    json_data = uploaded_json.read().decode('utf-8')
                except Exception as e:
                    st.error(f"❌ Error reading JSON file: {str(e)}")
        
        else:
            json_data = st.text_area(
                "Paste your JSON data here:",
                height=300,
                placeholder='[{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]'
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        if json_data:
            st.markdown('<div class="feature-box">', unsafe_allow_html=True)
            st.subheader("📊 Conversion Results")
            
            # Convert JSON to DataFrame
            df, error = json_to_csv_converter(json_data)
            
            if error:
                st.error(f"❌ {error}")
            else:
                st.success("✅ JSON converted successfully!")
                st.info(f"📊 Shape: {df.shape[0]} rows × {df.shape[1]} columns")
                
                # Display preview
                st.subheader("🔍 Data Preview")
                st.dataframe(df, use_container_width=True)
                
                # Convert to CSV
                csv_output = df.to_csv(index=False)
                
                # Download button
                st.download_button(
                    label="📥 Download CSV",
                    data=csv_output,
                    file_name="converted_data.csv",
                    mime="text/csv"
                )
            
            st.markdown('</div>', unsafe_allow_html=True)

def data_analysis_only():
    st.header("🔍 Data Analysis & Visualization Only")
    
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.write("Upload any CSV file to get AI-powered analysis and visualizations without conversion.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a CSV file for analysis",
        type="csv",
        help="Upload your CSV file for AI analysis and visualization"
    )
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            
            st.success(f"✅ File loaded successfully!")
            
            # Analysis and visualization (reuse code from csv_to_json_with_ai)
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.subheader("🔍 Data Overview")
                st.dataframe(df.head(), use_container_width=True)
                st.info(f"📊 Shape: {df.shape[0]} rows × {df.shape[1]} columns")
            
            with col2:
                # Data analysis
                analyzer = DataRelationshipAnalyzer()
                analysis = analyzer.analyze_data_types(df)
                relationships = analyzer.find_relationships(df, analysis)
                
                st.subheader("📈 Data Analysis")
                
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("📊 Numerical", len(analysis['numerical']))
                with col_b:
                    st.metric("🏷️ Categorical", len(analysis['categorical']))
                with col_c:
                    st.metric("📅 DateTime", len(analysis['datetime']))
            
            # Generate visualizations
            if relationships['has_relationships']:
                st.header("🎨 AI-Generated Visualizations")
                
                with st.spinner("🎨 Generating visualizations..."):
                    viz_generator = AIVisualizationGenerator()
                    visualizations, error = viz_generator.generate_visualizations(df, analysis, relationships)
                
                if visualizations:
                    tabs = st.tabs([viz['title'] for viz in visualizations])
                    
                    for tab, viz in zip(tabs, visualizations):
                        with tab:
                            st.plotly_chart(viz['figure'], use_container_width=True)
                            st.info(f"ℹ️ {viz['description']}")
                else:
                    st.warning("⚠️ Unable to generate meaningful visualizations")
            else:
                st.warning("⚠️ No significant relationships found for visualization")
                
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")

# Sidebar information
with st.sidebar:
    st.markdown("---")
    st.subheader("ℹ️ About")
    st.markdown("""
    **Features:**
    - 🔄 CSV ↔ JSON conversion
    - 🧠 AI-powered data analysis
    - 📊 Automatic visualization generation
    - 🎨 Smart relationship detection
    - 📁 Large file support
    - 💾 Easy download options
    """)
    
    st.markdown("---")
    st.subheader("📊 Supported Data Types")
    st.markdown("""
    - **Numerical:** For correlations and distributions
    - **Categorical:** For grouping and comparisons  
    - **DateTime:** For time series analysis
    - **Text:** Basic handling and analysis
    """)
    
    st.markdown("---")
    st.subheader("🎯 AI Visualization Logic")
    st.markdown("""
    **Priority Order:**
    1. Strong correlations (r > 0.4)
    2. Categorical relationships
    3. Distribution analysis
    4. Time series patterns
    5. Multi-dimensional analysis
    """)

if __name__ == "__main__":
    main()
