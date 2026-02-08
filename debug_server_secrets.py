import subprocess
import tempfile
import os
import time
import requests

# Create a temporary script to run on the server side to check the secret key
debug_script = '''
import os
from dotenv import load_dotenv
from backend.src.services.auth import SECRET_KEY, ALGORITHM

# Load environment
load_dotenv("backend/.env")

print(f"Server SECRET_KEY: {repr(SECRET_KEY)}")
print(f"Server ALGORITHM: {ALGORITHM}")
'''

# Save the debug script temporarily
with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
    f.write(debug_script)
    temp_script_path = f.name

try:
    # Run the debug script
    result = subprocess.run(['python', temp_script_path], 
                          capture_output=True, text=True, cwd=os.getcwd())
    print("Server-side secret key check:")
    print(result.stdout)
    if result.stderr:
        print("Errors:", result.stderr)
finally:
    # Clean up
    os.unlink(temp_script_path)