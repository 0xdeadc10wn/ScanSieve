# Test Plan

Automated tests will be added alongside the implementation. This file records the behaviours the first version must verify.

## XML input and host discovery

- A valid Nmap XML file with one host.
- A valid file with multiple hosts.
- IPv4 addresses.
- IPv6 addresses.
- A host with more than one address entry.
- A host with no address entry.
- An XML file with no host elements.
- An empty XML file.
- Malformed XML.
- A path that does not exist.
- A path that exists but cannot be read.

## Port and service extraction for v0.1

- A host with multiple open TCP ports.
- A host with open UDP ports.
- Closed and filtered ports are not counted as open.
- A port with a service name but no product or version.
- A port whose service element is absent.
- A service with product, version and extra information.
- A host with no ports.

## Test data

Use examples/sample-scan.xml as the initial synthetic fixture. Add small focused fixtures when an edge case is difficult to represent clearly in that file.

Do not use real client scans or private target data as committed test fixtures.
