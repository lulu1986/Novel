import os
import base64
import sys

sys.stdout.reconfigure(encoding='utf-8')
path = 'out3.txt'

if os.path.exists(path):
    print(f"{path} exists.")
    with open(path, 'rb') as f:
        data = f.read()
    
    b64_str = base64.b64encode(data).decode('utf-8')
    print("Base64:")
    print(b64_str)
    
    print("Decoded Unicode:")
    try:
        print(data.decode('utf-8'))
    except UnicodeDecodeError:
        print(data.decode('gbk', errors='replace'))
else:
    print(f"{path} does not exist.")