#!/usr/bin/env python3
"""
Quick launcher for the Streamlit CSV-JSON converter web app.
"""

import subprocess
import sys
import webbrowser
import time
import os

def launch_app():
    """Launch the Streamlit application."""
    print("🚀 Starting CSV ↔ JSON Converter & AI Visualizer...")
    print("=" * 60)
    
    # Change to the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    try:
        # Start Streamlit app
        print("📊 Launching Streamlit application...")
        
        # For Windows
        if sys.platform == "win32":
            python_cmd = "C:/Users/mishr/AppData/Local/Programs/Python/Python312/python.exe"
        else:
            python_cmd = "python3"
        
        cmd = [python_cmd, "-m", "streamlit", "run", "streamlit_app.py", "--server.port", "8501"]
        
        print(f"💻 Command: {' '.join(cmd)}")
        print("🌐 The app will open at: http://localhost:8501")
        print("=" * 60)
        print("✨ Features available:")
        print("   📊 CSV to JSON conversion with AI visualization")
        print("   📁 JSON to CSV conversion for big data")
        print("   🧠 AI-powered relationship detection")
        print("   🎨 Auto-generated visualizations (up to 3)")
        print("   📈 Smart data analysis")
        print("=" * 60)
        print("💡 To stop the app, press Ctrl+C in this terminal")
        print()
        
        # Open browser after a short delay
        def open_browser():
            time.sleep(3)
            webbrowser.open("http://localhost:8501")
        
        import threading
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()
        
        # Run Streamlit
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error launching application: {e}")
        print("\n🛠️ Troubleshooting:")
        print("1. Ensure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check if Streamlit is installed: pip install streamlit")
        print("3. Try running manually: streamlit run streamlit_app.py")

if __name__ == "__main__":
    launch_app()
