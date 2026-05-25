# Port Scanner

A simple TCP port scanner written in Python.

## Usage
python port_scanner.py <host> <start_port> <end_port>

## Example
python port_scanner.py 127.0.0.1 1 1024
python port_scanner.py 192.168.1.1 1 1024

## What it does
Scans a range of ports on a target host and prints which ones are open.
Built using Python's socket library.
