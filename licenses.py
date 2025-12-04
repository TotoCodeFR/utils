import os
import sys
import shutil
import json
from datetime import datetime

def get_license_info():
    script_dir = os.path.dirname(os.path.realpath(__file__))
    json_path = os.path.join(script_dir, "licenses", "licenses.json")
    with open(json_path, 'r') as f:
        return json.load(f)

def main():
    license_info = get_license_info()
    args = sys.argv[1:]

    license_name = args[0] if len(args) > 0 else None
    name = args[1] if len(args) > 1 else None
    program_description = args[2] if len(args) > 2 else None
    year = args[3] if len(args) > 3 else str(datetime.now().year)

    while not license_name or license_name not in license_info:
        license_name = input("Enter a valid license name: ")

    while not name:
        name = input("Enter your name: ")

    while not program_description:
        program_description = input("Enter a program description: ")

    license_data = license_info[license_name]
    script_dir = os.path.dirname(os.path.realpath(__file__))
    license_file_path = os.path.join(script_dir, "licenses", license_data["path"])

    with open(license_file_path, 'r') as f:
        license_text = f.read()

    if license_data["year"]:
        license_text = license_text.replace(license_data["year"], year)
    if license_data["name"]:
        license_text = license_text.replace(license_data["name"], name)
    if license_data["description"]:
        license_text = license_text.replace(license_data["description"], program_description)

    # New feature: prompt for filename
    output_filename_prompt = f"Enter output filename (default: {license_name}): "
    output_filename = input(output_filename_prompt).strip()
    if not output_filename:
        output_filename = license_name

    destination_path = os.path.join(os.getcwd(), output_filename)
    with open(destination_path, 'w') as f:
        f.write(license_text)

    print(f"License '{license_name}' created successfully as '{output_filename}'.")

if __name__ == "__main__":
    main()
