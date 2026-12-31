# ScanSieve

**Turn Nmap XML into a clean, reviewable service inventory.**

ScanSieve is a small Python project for analysing Nmap XML output. It is being built as a practical learning project alongside hands-on penetration-testing labs.

> **Status: Early development.** The repository foundation is in place, but the analyser itself has not been implemented yet. The first coding milestone is to read an Nmap XML file and print the discovered host IP addresses.

## Why ScanSieve?

Nmap gives us detailed scan results. During a lab, it is useful to turn those results into a compact view that is easier to review, document and compare.

ScanSieve will read an existing XML scan file and organise the information. **Nmap remains responsible for scanning; ScanSieve only analyses the saved results.**

## Planned v0.1 scope

The first functional version will focus on the essentials:

- Read an Nmap XML file.
- List discovered hosts and their IPv4/IPv6 addresses.
- Display hostnames when available.
- Extract open TCP and UDP ports.
- Show the service name, product and version when Nmap provides them.
- Print a readable summary in the terminal.
- Handle missing files, invalid XML and incomplete service details without crashing.

The first development milestone is deliberately smaller: parse the XML and print the IP addresses found in it.

## Planned workflow

Run Nmap and save the result as XML:

~~~bash
nmap -sC -sV -p- -oX scan.xml <TARGET_IP>
~~~

Then pass the saved file to ScanSieve:

~~~bash
python3 scansieve.py scan.xml
~~~

On Windows, the planned command is:

~~~powershell
py scansieve.py scan.xml
~~~

These are the intended commands. They will become usable after the CLI is implemented.

## Example of the intended output

The following is a design example, not output from a working release:

~~~text
ScanSieve v0.1

Input: scan.xml

Hosts discovered : 2
Open ports       : 5

HOST: 192.0.2.10
Hostname: linux-lab.example.test

PORT      STATE  SERVICE  VERSION
22/tcp    open   ssh      OpenSSH 9.3
80/tcp    open   http     nginx 1.24.0
443/tcp   open   https    nginx 1.24.0

HOST: 198.51.100.20
Hostname: windows-lab.example.test

PORT      STATE  SERVICE       VERSION
445/tcp   open   microsoft-ds  Not provided
5985/tcp  open   http          Microsoft HTTPAPI 2.0
~~~

## Project layout

~~~text
ScanSieve/
├── docs/
│   └── ROADMAP.md
├── examples/
│   └── sample-scan.xml
├── tests/
│   └── README.md
├── .gitignore
└── README.md
~~~

The Python entry point and test code will be added as we implement the first milestone.

## Technical direction

- **Language:** Python
- **Target:** Python 3.10+
- **Initial dependencies:** Python standard library only
- **XML parser:** xml.etree.ElementTree
- **CLI approach:** argparse when command-line options are introduced

The goal is to keep the first version small and understandable. Dependencies will only be added when there is a clear reason.

## What ScanSieve will not do

ScanSieve is not intended to:

- Run scans or connect to target hosts.
- Exploit discovered services.
- Declare a service vulnerable based only on its banner.
- Invent CVE matches or claim that a finding is exploitable.

It should report evidence from the XML accurately and leave security conclusions to the person analysing the target.

## Sample data and privacy

The file at examples/sample-scan.xml is synthetic test data. Its addresses belong to documentation-only IP ranges and do not represent real machines.

Do not commit raw scans from private networks, client environments or active lab targets. Keep personal scan output outside the repository (for example, in a local scan-results/ directory, which is ignored by Git).

## Development

The roadmap lives in [docs/ROADMAP.md](docs/ROADMAP.md). The planned test cases are recorded in [tests/README.md](tests/README.md).

ScanSieve is being developed incrementally. The aim is to understand and test each part rather than generate a large codebase all at once.
