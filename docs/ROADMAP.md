# ScanSieve Roadmap

This roadmap describes the intended scope. A feature is not complete just because it appears here; it will be marked complete only after implementation and testing.

## Current status

**Stage:** Repository foundation

- [x] Rename the project to ScanSieve.
- [x] Define the first release scope.
- [x] Add synthetic Nmap XML sample data.
- [x] Document the initial test plan.
- [ ] Implement the XML parsing milestone.

## Milestone 1: Read an Nmap XML file

This is the first coding task.

- [ ] Accept an XML file path.
- [ ] Check that the file exists and can be read.
- [ ] Parse the XML document using Python's standard library.
- [ ] Find each host's IPv4 and IPv6 address.
- [ ] Print the discovered addresses.
- [ ] Handle malformed XML and files that contain no host addresses.
- [ ] Add tests for normal, empty and invalid input.

**Completion condition:** Running the program against examples/sample-scan.xml prints both sample IP addresses. Invalid input produces a useful error instead of a traceback.

## v0.1: Terminal service inventory

After Milestone 1 is complete:

- [ ] Display discovered hosts and hostnames.
- [ ] Extract open TCP and UDP ports.
- [ ] Display protocol, port number and state.
- [ ] Display service name, product, version and extra information when present.
- [ ] Show totals for discovered hosts and open ports.
- [ ] Keep unknown or missing service details explicit.
- [ ] Add tests using the sample XML and edge-case fixtures.
- [ ] Document installation and working CLI usage.

**Out of scope for v0.1:** Markdown export, JSON export, scan comparison, CVE matching and automated enumeration suggestions.

## v0.2: Report exports

- [ ] Export the service inventory to Markdown.
- [ ] Export structured results to JSON.
- [ ] Add an option to choose the output file.
- [ ] Test that exported reports contain the same findings as the terminal summary.

## v0.3: Enumeration references

- [ ] Add optional, service-specific enumeration references.
- [ ] Keep suggestions informational and manually reviewable.
- [ ] Link to trusted documentation and relevant sections of the project's own notes.
- [ ] Never label a service exploitable based only on a port or banner.

## v0.4: Compare scan files

- [ ] Accept two Nmap XML files.
- [ ] Identify hosts and ports added or removed.
- [ ] Identify service details that changed.
- [ ] Produce a readable comparison report.
- [ ] Handle hosts that appear in only one scan.

## v0.5: CLI improvements

- [ ] Add clear command-line options and help output.
- [ ] Add filtering by host, protocol or port.
- [ ] Improve error messages and input validation.
- [ ] Review the interface based on real use.

## Design principles

1. **Evidence first:** report what the XML contains; do not invent findings.
2. **Read-only:** analyse saved scan files without connecting to targets.
3. **Small steps:** implement one capability at a time.
4. **Testable:** important parsing behaviour should have automated tests.
5. **Understandable:** prefer straightforward Python over unnecessary abstractions.
