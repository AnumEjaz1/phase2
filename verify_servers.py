"""
Verification script to check if both frontend and backend servers are running correctly
"""

import requests
import subprocess
import sys
import time

def check_backend():
    """Check if backend server is running."""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "healthy":
                print("✅ Backend server: RUNNING - Healthy")
                return True
    except Exception as e:
        print(f"❌ Backend server: NOT ACCESSIBLE - {e}")
        return False

def check_frontend():
    """Check if frontend server is running."""
    try:
        response = requests.get("http://localhost:3001", timeout=5)
        if response.status_code == 200 or response.status_code == 404:
            # 404 is fine for Next.js app without specific route
            print("✅ Frontend server: RUNNING - Accessible")
            return True
    except Exception as e:
        print(f"❌ Frontend server: NOT ACCESSIBLE - {e}")
        return False

def main():
    print("🔍 Verifying Todo Application Servers...\n")

    backend_ok = check_backend()
    frontend_ok = check_frontend()

    print(f"\n📊 Summary:")
    print(f"   Backend (API): {'✅ RUNNING' if backend_ok else '❌ NOT RUNNING'}")
    print(f"   Frontend (UI): {'✅ RUNNING' if frontend_ok else '❌ NOT RUNNING'}")

    if backend_ok and frontend_ok:
        print(f"\n🎉 SUCCESS: Both servers are running correctly!")
        print(f"   - Backend API: http://localhost:8000")
        print(f"   - Frontend UI: http://localhost:3001")
        print(f"   - Note: Frontend is running on port 3001 (port 3000 was in use)")
        return 0
    else:
        print(f"\n💥 FAILURE: Some servers are not running correctly!")
        return 1

if __name__ == "__main__":
    sys.exit(main())