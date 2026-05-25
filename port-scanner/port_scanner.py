import socket
import sys

# socket lets us open network connections
# sys lets us read command-line arguments


def scan_port(host, port):
    """Try to connect to host:port. Return True if open, False if closed."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)          # wait max 1 second per port
        result = s.connect_ex((host, port))
        s.close()
        return result == 0      # 0 means connection succeeded = port open
    except socket.error:
        return False


def main():
    if len(sys.argv) != 4:
        print("Usage: python port_scanner.py <host> <start_port> <end_port>")
        print("Example: python port_scanner.py 127.0.0.1 1 1024")
        sys.exit(1)

    host = sys.argv[1]
    start = int(sys.argv[2])
    end   = int(sys.argv[3])

    print(f"Scanning {host} ports {start}-{end}...")

    for port in range(start, end + 1):
        if scan_port(host, port):
            print(f"  [OPEN]  port {port}")

    print("Done.")


if __name__ == "__main__":
    main()
