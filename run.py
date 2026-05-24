#!/usr/bin/env python3
"""
Bus Pass Booking System - Startup Script
"""

import os
import sys
from app import app, init_db, populate_sample_data

def main():
    """Main function to start the application"""
    print("🚌 Starting Bus Pass Booking System...")
    print("=" * 50)
    
    # Initialize database
    print("📊 Initializing database...")
    init_db()
    
    # Populate sample data
    print("🎯 Loading sample data...")
    populate_sample_data()
    
    print("✅ System ready!")
    print("=" * 50)
    print("🌐 Access the application at: http://localhost:5000")
    print("👤 Admin login: username=admin, password=admin123")
    print("=" * 50)
    
    # Start the Flask application
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()