#!/bin/bash

# Install the required dependencies
pip install tweepy requests beautifulsoup4 scikit-learn nltk joblib

# Train the model
python classification.py

# Run the real-time monitoring module
python real_time_monitoring.py