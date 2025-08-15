#!/usr/bin/env python3
"""Development server script."""

import subprocess
import sys
from pathlib import Path

def main():
    """Run the development server."""
    project_root = Path(__file__).parent.parent
    
    try:
        # Try to import app to verify everything works
        sys.path.insert(0, str(project_root))
        from app.main import app
        print("✅ Application imported successfully")
        
        # Run the server
        subprocess.run([
            "uvicorn", "app.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ], cwd=project_root)
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure to install dependencies: pip install -r requirements.txt")
        return 1
    except subprocess.CalledProcessError:
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
