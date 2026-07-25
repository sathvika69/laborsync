import sys
import os

# Add root folder to sys.path so backend import works cleanly on Vercel
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app import app

# Export for Vercel Serverless Function handler
app = app
