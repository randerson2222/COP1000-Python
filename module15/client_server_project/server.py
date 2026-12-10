import socket
import threading
import errno
import sys

IP = '127.0.0.1'
PORT = 5050

def get_num_client_threads() -> int:
  client_count = sum(
    1 for t in threading.enumerate() if getattr(t, "_target", None) is handle_client
  )
  return client_count

def get_conn_str(conn) -> str:
  remote_ip, remote_port = conn.getpeername()
  fd = conn.fileno()
  conn_str = f"[fd={fd}][remote ip: {remote_ip}][remote port: {remote_port}]"
  return conn_str

def handle_client(conn, addr):
    conn_str = get_conn_str(conn)
    print(f"new connection: {conn_str}")
    print(f"active connections: {get_num_client_threads()}")
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            data_str = data.decode()
            print(f"received: {data_str} {conn_str}")
            conn.sendall(data)
        except Exception as e:
            print(f"unknown error: {e}")
            break
    conn.close()
    print(f"disconnected: {conn_str}")
    print(f"active connections: {get_num_client_threads()-1}")

def start_server():
  s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
  try:
    s.bind((IP, PORT))
  except OSError as e:
    if e.errno == errno.EADDRINUSE:
      print(f"error: port {PORT} is already in use.")
    else:
      print(f"unknown OSError: {e}")
    return
  except Exception as e:
    print(f"unknown error: {e}")
    return
  s.listen()
  local_ip, local_port = s.getsockname()
  print(f"listening on: [local ip: {local_ip}][local port: {local_port}]")
  print("press Ctrl+C to stop the server.\n")
  try:
    while True:
      conn, addr = s.accept()
      threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
  except KeyboardInterrupt:
    print("\nserver is shutting down...")
  finally:
    s.close()
    print("server socket closed.")

def main():
  print("== Server ==")
  start_server()

if __name__ == '__main__':
  try:
    main()
  except KeyboardInterrupt:
    print("exited.")
    sys.exit(0)
