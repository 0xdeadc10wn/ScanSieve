# ScanSieve Development Checkpoints

This is the working guide for building ScanSieve one small step at a time. Follow the checkpoints in order. Do not jump ahead because a later feature looks more exciting.

A checkpoint is complete only when its **Done when** condition is met. Mark it complete after you have written, run and understood the code.

## Project target

ScanSieve reads an existing Nmap XML file and turns the information it contains into a clear terminal service inventory.

- Nmap performs the scan.
- ScanSieve reads the saved XML file.
- ScanSieve does not connect to targets or perform exploitation.
- ScanSieve reports evidence from the file. It does not guess that a service is vulnerable.

## Technology

- Python 3.10+
- Python Standard Library for the first release
- `xml.etree.ElementTree` for XML parsing
- `argparse` for command-line input
- `pathlib` for file paths
- `unittest` for initial tests

No third-party packages are required for v0.1.

---

# Part A: Build the first working parser

## Checkpoint 0: Prepare your local workspace

**Objective:** Get the project running locally before writing application code.

Tasks:

- [ ] Clone the ScanSieve repository.
- [ ] Open the project directory in your editor.
- [ ] Check that Python is version 3.10 or newer.
- [ ] Open `examples/sample-scan.xml` in a text editor.
- [ ] Run a simple Python file to confirm your interpreter works.

Concepts to understand:

- What a repository is.
- What the project folders contain.
- How to run a Python script from the terminal.
- The difference between a Python interpreter and a Python library.

**Done when:** You can run a Python file from the ScanSieve directory and can open the sample XML file.

## Checkpoint 1: Understand the Nmap XML structure

**Objective:** Know what data the program needs to extract before trying to code the parser.

Open `examples/sample-scan.xml` and locate these elements:

- `nmaprun`: the document's root element.
- `host`: one discovered host.
- `status`: whether the host is up or down.
- `address`: an IP address and its address type.
- `hostnames/hostname`: a hostname, when available.
- `ports/port`: one scanned port.
- `state`: the port state, such as open or closed.
- `service`: service details, when Nmap has them.

Tasks:

- [ ] Find both host elements in the sample.
- [ ] Find the IP address for each host.
- [ ] Find one hostname.
- [ ] Find the TCP port 22 entry.
- [ ] Identify where its state and service version are stored.
- [ ] Notice that some service details can be missing.

Concepts to understand:

- XML elements.
- XML attributes.
- Parent and child elements.
- Why a parser must handle missing optional elements.

**Done when:** You can look at the sample XML and explain where the host IP, hostname, port number, port state and service version are stored.

## Checkpoint 2: Create the Python entry point

**Objective:** Create the script that will become the ScanSieve command-line program.

Tasks:

- [ ] Create `scansieve.py` in the repository root.
- [ ] Add a short module docstring describing its purpose.
- [ ] Add a main function.
- [ ] Add the standard Python main guard.
- [ ] Print a temporary message to prove the script runs.

Concepts to understand:

- Python files and modules.
- Functions.
- The `if __name__ == "__main__"` pattern.
- Why a main function is useful.

**Done when:** Running `python3 scansieve.py` executes the main function and prints your temporary message.

## Checkpoint 3: Accept an XML file path

**Objective:** Let the user tell ScanSieve which XML file to analyse.

Tasks:

- [ ] Use `argparse` to accept one required input file argument.
- [ ] Give the argument a clear name and help description.
- [ ] Print the path supplied by the user.
- [ ] Try the script with `examples/sample-scan.xml`.
- [ ] Try the script without an argument and inspect the help/error output.

Concepts to understand:

- Command-line arguments.
- Positional arguments.
- `argparse.ArgumentParser`.
- `add_argument()`.
- `parse_args()`.

Expected usage:

~~~bash
python3 scansieve.py examples/sample-scan.xml
~~~

**Done when:** ScanSieve accepts a file path from the terminal and displays the path. It should not yet parse the XML.

## Checkpoint 4: Read and parse the XML file

**Objective:** Load the supplied file and get the XML document's root element.

Tasks:

- [ ] Use `pathlib.Path` to represent the input path.
- [ ] Check whether the path exists and points to a file.
- [ ] Use `xml.etree.ElementTree` to parse the XML.
- [ ] Retrieve the root element.
- [ ] Print the root element's tag as a temporary debugging step.

Concepts to understand:

- Objects and methods.
- File paths.
- `Path.exists()` and `Path.is_file()`.
- `ET.parse()`.
- `.getroot()`.
- What an XML root element is.

**Done when:** Running ScanSieve with the sample file prints `nmaprun` as the root tag.

## Checkpoint 5: Find all host elements

**Objective:** Locate every host described in the XML file.

Tasks:

- [ ] Find all `host` elements below the root.
- [ ] Store the results in a variable.
- [ ] Count the host elements.
- [ ] Print the number of hosts found.

Concepts to understand:

- Lists.
- Loops.
- `.findall()`.
- The difference between finding one element and finding multiple elements.

**Done when:** The sample file reports two host elements.

## Checkpoint 6: Extract host IP addresses

**Objective:** Extract the IP address or addresses associated with each host.

Tasks:

- [ ] Loop through every host.
- [ ] Find its `address` elements.
- [ ] Read the `addr` attribute.
- [ ] Read the `addrtype` attribute.
- [ ] Support IPv4 and IPv6 address entries.
- [ ] Do not assume every host has exactly one address.
- [ ] Print the addresses under the correct host.

Concepts to understand:

- Nested loops.
- Element attributes.
- `.get()`.
- Handling multiple matching elements.

Expected sample addresses:

- `192.0.2.10`
- `198.51.100.20`

**Done when:** ScanSieve prints both sample IP addresses and associates each address with its host.

## Checkpoint 7: Handle invalid input safely

**Objective:** Make the parser fail with useful messages rather than an unhelpful Python traceback.

Tasks:

- [ ] Try a path that does not exist.
- [ ] Try a path that points to a directory.
- [ ] Try an empty XML file.
- [ ] Try malformed XML.
- [ ] Handle file-reading errors.
- [ ] Print a useful error message for each expected input problem.
- [ ] Exit with a non-zero status when the program cannot continue.

Concepts to understand:

- Exceptions.
- `try` and `except`.
- `FileNotFoundError`.
- `PermissionError`.
- `xml.etree.ElementTree.ParseError`.
- `sys.exit()` or parser error handling.

**Done when:** Each invalid input produces a clear message and a failure exit status, without an unexplained traceback.

## Checkpoint 8: Extract hostnames and host status

**Objective:** Add useful context to each discovered host.

Tasks:

- [ ] Read the host's status state.
- [ ] Find hostname entries when present.
- [ ] Support a host with no hostname.
- [ ] Support a host with more than one hostname entry.
- [ ] Use an explicit fallback such as `Unknown` when a hostname is absent.

Concepts to understand:

- Optional XML elements.
- Checking whether an element exists before reading it.
- Lists of values.
- Safe fallback values.

**Done when:** Each host has its address, status and hostname information, without crashing when a hostname is missing.

## Checkpoint 9: Extract port information

**Objective:** Read the ports discovered for each host.

For every port element, extract:

- [ ] Protocol, such as TCP or UDP.
- [ ] Port number.
- [ ] Port state, such as open, closed or filtered.

Concepts to understand:

- Nested XML structure.
- Reading attributes from child elements.
- Converting text attributes to integers when appropriate.
- Keeping protocol and port number as separate values.

**Done when:** ScanSieve can display all port entries in the sample file with their protocol, number and state.

## Checkpoint 10: Keep only open ports in the service inventory

**Objective:** Make the initial report focus on open ports while preserving correct counts.

Tasks:

- [ ] Check each port's state.
- [ ] Add only ports whose state is `open` to the open-port inventory.
- [ ] Do not treat closed or filtered ports as open.
- [ ] Count open TCP and UDP ports correctly.
- [ ] Handle a host that has no port entries.

Concepts to understand:

- Conditional statements.
- Filtering a list.
- Counters.
- Why a port's state matters.

**Done when:** The sample file produces five open ports, and a test port marked closed or filtered is not included in that count.

## Checkpoint 11: Extract service details

**Objective:** Read the service information Nmap provides for each open port.

Possible fields include:

- [ ] Service name.
- [ ] Product.
- [ ] Version.
- [ ] Extra information.
- [ ] Tunnel information, when present.

Important: A `service` element or some of its attributes may be missing. Do not invent values. Represent missing information clearly, for example as `Not provided`.

Concepts to understand:

- Optional child elements.
- Optional attributes.
- Building a readable value from several fields.
- Why a banner or service name is evidence, not proof of a vulnerability.

**Done when:** ScanSieve displays the available service details and handles missing service information without crashing.

## Checkpoint 12: Organise parsed data

**Objective:** Separate XML parsing from terminal printing.

Tasks:

- [ ] Decide what information one host record should contain.
- [ ] Store host information in dictionaries or another simple structure.
- [ ] Store each host's open ports as a list.
- [ ] Keep parsing logic separate from output logic.
- [ ] Use functions with clear responsibilities.

A possible conceptual structure (not mandatory exact code):

~~~text
Host
├── address
├── hostname
├── status
└── open_ports
    ├── protocol
    ├── port
    ├── service
    ├── product
    └── version
~~~

Concepts to understand:

- Dictionaries.
- Lists of dictionaries.
- Returning values from functions.
- Passing data between functions.

**Done when:** The parser can return structured host and port data without printing the final report itself.

## Checkpoint 13: Print the terminal report

**Objective:** Turn the structured data into a readable terminal summary.

Tasks:

- [ ] Print the ScanSieve name and version.
- [ ] Show the input filename.
- [ ] Show the number of hosts discovered.
- [ ] Show the total number of open ports.
- [ ] Print a separate section for each host.
- [ ] Print a readable port table.
- [ ] Display available service details.
- [ ] Display a clear fallback when details are missing.
- [ ] Keep output readable when a hostname or service version is long.

Concepts to understand:

- String formatting and f-strings.
- Formatting columns.
- Loops over structured data.
- Separating presentation from parsing.

**Done when:** The sample file produces a clean report containing both hosts and all five open ports.

## Checkpoint 14: Test the first release

**Objective:** Check normal behaviour and edge cases before calling v0.1 complete.

Use Python's built-in `unittest` module initially.

Test at least:

- [ ] The sample XML returns two hosts.
- [ ] The sample XML returns five open ports.
- [ ] IPv4 addresses are extracted.
- [ ] IPv6 addresses are extracted from a fixture.
- [ ] A missing hostname is handled.
- [ ] Missing service details are handled.
- [ ] Closed and filtered ports are not counted as open.
- [ ] A missing input file is handled.
- [ ] Malformed XML is handled.
- [ ] An XML document with no hosts is handled.

Concepts to understand:

- Test cases.
- Assertions.
- Test fixtures.
- Running tests.
- Regression testing.

**Done when:** All tests pass and you can explain what each test verifies.

## Checkpoint 15: Package and document v0.1

**Objective:** Make the first version understandable and usable by someone other than its author.

Tasks:

- [ ] Review the README and replace planned commands with commands that actually work.
- [ ] Document the supported Python version.
- [ ] Document input requirements.
- [ ] Document known limitations.
- [ ] Remove debugging output.
- [ ] Review error messages.
- [ ] Run all tests one final time.
- [ ] Tag the release as `v0.1.0` after the implementation is genuinely complete.

**Done when:** A new user can follow the README, run ScanSieve on the sample XML and understand its output.

---

# Part B: Future releases

Do not start these until v0.1 works and is tested.

## v0.2: Export reports

- [ ] Add Markdown report export.
- [ ] Add JSON report export.
- [ ] Allow the user to choose an output path.
- [ ] Test exported content against the parsed data.
- [ ] Document the new options.

## v0.3: Service enumeration references

- [ ] Create a small service-to-reference mapping.
- [ ] Show relevant manual enumeration references for recognised services.
- [ ] Keep references separate from parsed evidence.
- [ ] Clearly label them as suggestions, not vulnerability findings.
- [ ] Test unknown and recognised service names.

## v0.4: Compare two scans

- [ ] Accept a baseline XML file and a newer XML file.
- [ ] Match hosts using their addresses.
- [ ] Identify hosts added or missing.
- [ ] Identify open ports added or removed.
- [ ] Identify service metadata changes.
- [ ] Produce a comparison report.
- [ ] Test hosts and ports that appear in only one scan.

## v0.5: CLI filters and usability

- [ ] Add filters for host, protocol and port.
- [ ] Add clear help text and examples.
- [ ] Improve report formatting based on real use.
- [ ] Review performance with larger XML files.
- [ ] Add tests for each new option.

---

# How to work through the checkpoints

1. Work on **one checkpoint at a time**.
2. Read the objective and concepts before coding.
3. Try to implement the task yourself.
4. Run the program after each small change.
5. When stuck, ask for a hint before asking for the complete solution.
6. Do not mark a checkpoint complete until its completion condition is met.
7. Make a Git commit when a checkpoint is complete and the program still works.

## Suggested Git commit style

Use descriptive messages, for example:

- `Start ScanSieve Python entry point`
- `Add command-line input path`
- `Parse Nmap XML input`
- `Extract host IP addresses`
- `Handle invalid XML input`

## Current next task

**Start with Checkpoint 0.** Do not write the XML parser yet. First make sure the repository is cloned, Python runs locally and you have inspected the sample XML.

The goal is to build a tool you understand, not just a tool that happens to run.
