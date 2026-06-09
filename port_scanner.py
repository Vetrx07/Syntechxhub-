import socket
import threading

target = input("Enter Target IP/Host: ")
start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED")

        sock.close()

    except socket.timeout:
        print(f"Port {port}: TIMEOUT")

    except Exception as e:
        print(f"Error on port {port}: {e}")

threads = []

for port in range(start_port, end_port + 1):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\nScan Completed!")
