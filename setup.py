from setuptools import setup, find_packages

setup(
    name="fake-news-detector",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pandas==2.0.3",
        "numpy==1.24.3",
        "scikit-learn==1.3.0",
        "requests==2.31.0",
        "textblob==0.17.1",
        "nltk==3.8.1",
        "joblib==1.3.2",
        "plotly==5.15.0",
        "newspaper3k==0.2.8",
        "textstat==0.7.3",
    ],
    author="Fake News Detection Team",
    description="A real-time fake news detection system using TAO optimization",
    python_requires=">=3.8",
)