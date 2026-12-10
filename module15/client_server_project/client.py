import socket
import sys
import threading
import os
import signal

IP = '127.0.0.1'
PORT = 5050
QUIT_STR = "quit"

# A flag to prevent duplicate disconnection messages
connection_active = True

def receive_messages(s, s_str):
  """Background thread to receive server messages and detect server disconnects."""
  global connection_active
  try:
    print("enter msg: ", end="", flush=True)
    while True:
      response = s.recv(1024)
      if not response:
        if connection_active:
          print(f"\nserver closed connection: {s_str}")
          connection_active = False
        break
      response_str = response.decode()
      print(f" response: {response_str}")
      print("enter msg: ", end="", flush=True)
  except ConnectionResetError:
    if connection_active:
      print(f"\nerror: connection reset by server: {s_str}")
      connection_active = False
  except Exception as e:
    print(f"\nunknown error: {e}")
  finally:
    # Send SIGINT to the main thread to break the blocking input() call
    os.kill(os.getpid(), signal.SIGINT)

def start_client():
  global connection_active
  s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  try:
    s.connect((IP, PORT))
  except ConnectionRefusedError:
    print("error: connection refused. server not running?")
    return
  except Exception as e:
    print(f"unknown error: {e}")
    return
  s_ip, s_port = s.getpeername()
  s_str = f"[ip: {s_ip}][port: {s_port}]"
  print(f"connected to server: {s_str}")
  print(f"enter {QUIT_STR} to disconnect.\n")
  receiver_thread = threading.Thread(target=receive_messages, args=(s, s_str), daemon=True)
  receiver_thread.start()
  try:
    while True:
      if not receiver_thread.is_alive():
        break
      try:
        msg_str = input()
      except EOFError:
        break
      if msg_str.strip() == QUIT_STR:
        break
      if not receiver_thread.is_alive():
        break
      if not msg_str.strip():
        continue
      msg_data = msg_str.encode()
      try:
        s.sendall(msg_data)
      except (BrokenPipeError, ConnectionResetError):
        if connection_active:
          print("error: broken pipe. server disconnected.")
          connection_active = False
        break
      except Exception as e:
        print(f"unknown error: {e}")
        break
  except KeyboardInterrupt:
    print("\nclient is shutting down...")
  finally:
    s.close()
    if connection_active:
      print(f"disconnected from server: {s_str}")
      connection_active = False

def main():
  print("== Client ==")
  start_client()

if __name__ == '__main__':
  try:
    main()
  except KeyboardInterrupt:
    print("exited.")
    sys.exit(0)
