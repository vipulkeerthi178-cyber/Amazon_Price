import os

print(f"CWD: {os.getcwd()}")
print(f"File: {__file__}")

current_folder = os.path.dirname(os.path.abspath(__file__))
print(f"Calculated current_folder: {current_folder}")

print("\nListing files in current_folder:")
try:
    files = os.listdir(current_folder)
    for f in files:
        print(f"  {repr(f)}")
except Exception as e:
    print(f"Error listing files: {e}")

links_path = os.path.join(current_folder, "links.txt")
print(f"\nTrying to open: {links_path}")

if os.path.exists(links_path):
    print("  File exists!")
    try:
        with open(links_path, "r", encoding='utf-8') as f:
            content = f.read()
            print(f"  Content length: {len(content)}")
            print(f"  Content repr: {repr(content)}")
    except Exception as e:
        print(f"  Error opening file: {e}")
else:
    print("  File does NOT exist!")
