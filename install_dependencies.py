import subprocess
import sys
import nltk

def install_packages():
    packages = [
        "pandas==2.0.3", 
        "numpy==1.24.3",
        "scikit-learn==1.3.0",
        "requests==2.31.0",
        "textblob==0.17.1",
        "nltk==3.8.1",
        "joblib==1.3.2",
        "plotly==5.15.0",
        "newspaper3k==0.2.8"
    ]
    
    for package in packages:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    
    print("Installing NLTK data...")
    nltk.download('punkt')
    nltk.download('stopwords')
    
    print("All dependencies installed successfully!")

if __name__ == "__main__":
    install_packages()