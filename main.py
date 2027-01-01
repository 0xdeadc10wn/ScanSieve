import xml.etree.ElementTree as ET
import argparse
from pathlib import Path
import sys
import os
import unittest
import json

# useage should be like this: python main.py -i file.xml -o output.json
parser = argparse.ArgumentParser(description='Convert XML to JSON')
parser.add_argument('-i','--input',type=str,required=True,help='Input XML file path')
parser.add_argument('-o','--output',type=str,required=True,help='Output JSON')
args = parser.parse_args()

# print(f"Input file:{args.input}")
# print(f"Output file:{args.output}")

# Now check if the input file exist in the system 

input_file = Path(args.input)
if not input_file.exists():
    print(f"{args.input} does not exist.")
    sys.exit(1)
if not input_file.is_file():
    print(f"{args.input} is not a file.")
    sys.exit(1)
if input_file.suffix.lower() !='.xml':
    print(f"{args.input} is not a xml file")
    sys.exit(1)

print(f"[+] {args.input} accepted")
#Now File is being validated now next work start. 
#Check if input file contains data or not. 
if os.path.getsize(args.input) == 0:
    print(f"[-] File is empty")
    sys.exit(1)
try:
    tree = ET.parse(args.input)
    root=tree.getroot()
except (ET.ParseError,OSError,UnicodeDecodeError)as e:
    print(f"[-] Malformed XML! {e}")
    sys.exit(1)
    
#check whether the xml is nmap generated or not. This can be done by using nmap root element. Nmap have a root element named
#as root.tag=nmaprun , root.attrib.get("scanner")=="nmap" , and to check whether the report is complete or not we can do 
#something like root.find('finished/runstats'). If this exist then nmap output is complete+it's a nmap generated output
if root.tag == "nmaprun" and root.attrib.get("scanner") == "nmap":
    if root.find('runstats/finished') is not None:
        print(f"[+] Verified ") 
    else:
        print("[-] Nmap XML detected, but completion record is missing")
else:
    print("[-] XML is not nmap generated")

