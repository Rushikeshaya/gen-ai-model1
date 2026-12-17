"""
main.py – Launch script for Smart Industrial Energy AI Full-Stack Platform
Runs the FastAPI web server on http://localhost:8000
"""

import os
import sys
import uvicorn

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print("\n" + "="*70)
    print("⚡ Smart Industrial Energy AI – Web Platform")
    print("="*70)
    print(f"🌐 Full-Stack Modern Web UI: http://localhost:{port}")
    print(f"📄 API Documentation (Swagger): http://localhost:{port}/docs")
    print("="*70 + "\n")
    
    uvicorn.run("server:app", host="0.0.0.0", port=port, reload=False)
