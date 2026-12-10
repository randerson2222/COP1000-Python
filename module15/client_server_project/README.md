# Project Title
## Multithreaded Client/Server Message Application

# Description
This is a robust, lightweight, and cross-platform command-line message application
built in Python using TCP sockets and multithreading.
It features a concurrent Echo Server that can handle
multiple clients simultaneously and an interactive Client
that detects connection issues and handles server shutdowns immediately
without blocking or requiring extra user inputs.

# Project Files
- `server.py`: Houses the concurrent TCP server.
  It listens on port `5050`, handles incoming client connection requests,
  and runs an echo routine in dedicated worker threads.
- `client.py`: An interactive console-based client that reads user messages,
  sends them to the server, and prints echoed responses.
  It utilizes a background thread to instantly detect if the server goes offline or closes the connection.

# How Client/Server Communication Works
- **The Server**: Binds to `127.0.0.1:5050` and listens for incoming connections.
  When a client connects, the server accepts the connection and spawns a dedicated handler thread,
  returning immediately to wait for the next client.
- **The Client**: Initiates a TCP connection to `127.0.0.1:5050`.
  Once connected, it starts a daemon receiver thread to listen for data from the server
  while the main thread blocks on the user input prompt (`input()`).
- **Message Flow**:
  1. The user types a message in the client terminal.
  2. The main thread sends the encoded string over the TCP socket.
  3. The server handler thread receives the packet, decodes it, logs it,
     and immediately sends (echoes) the exact payload back.
  4. The client's background receiver thread reads the incoming echo,
     prints the response to the console, and re-displays the prompt.

# Multithreading
The server utilizes Python's `threading` library because network operations
(like waiting for clients with `accept()` and receiving payloads with `recv()`) are blocking operations.
Spawning a separate daemon thread for each connected client prevents a single slow or unresponsive client
from blocking other users from connecting to the server.

# How to Run the Project

This project requires multiple concurrent terminals,
each loading a different main python file, so I was not able to get it
running inside Colab code cells. For a workaround leveraging Colab's
Linux terminal feature, reference instructions below.

To run in Colab:
1. Open MilestoneProject3.ipynb in Colab.
2. Run all `%%writefile` cells in order.
3. Open Colab Terminal.
4. Click on Terminal tab to focus it.
5. Enter `tmux split-window -v` twice.
6. You should now have three window panes stacked like:
```
[window pane 1]
[window pane 2]
[window pane 3]
```
7. Use Ctrl+B then Up or Down to switch window panes.
8. Go to top window pane and run server using terminal instructions.
9. In bottom two window panes, run a client in each using terminal instructions.

To run in a terminal:
1. Open a terminal in the project directory.
2. Run server.py: `python server.py`
3. Open another terminal in the project directory.
4. Run client.py: `python client.py`
5. Enter messages.
6. Enter `quit` to disconnect.

# Python Concepts Used
1. **Socket Programming (`socket`)**:
   Creating TCP/IP sockets, binding, listening, accepting, connecting,
   and utilizing `SO_REUSEADDR` to avoid address-in-use blockages on restart.
2. **Multithreading (`threading`)**:
   Using `threading.Thread` with `daemon=True` to process tasks concurrently in the background.
3. **Signal & OS Interception (`signal`, `os`)**:
   Utilizing `os.kill(os.getpid(), signal.SIGINT)`
   to interrupt a blocking `input()` call in the main thread when a background thread
   encounters a connection drop.
4. **Exception Handling**:
   Using `try-except-finally` blocks to intercept network exceptions
   (`ConnectionResetError`, `BrokenPipeError`, `OSError`)
   and guarantee sockets are closed cleanly via `finally` blocks.
5. **Encoding/Decoding**: Handling data marshaling between raw bytes and Unicode strings
   using `.encode()` and `.decode()` during transport.

# Testing
- **Successful connections**:
  Verified that running the client while the server is active outputs on the server side
  a connection success banner showing the remote peer's IP, port, and file descriptor.
- **Multiple messages**:
  Verified that sending continuous messages to the server returns the exact message
  as an echo response instantly.
- **Disconnection**:
  Tested entering `quit` on the client, confirming it cleanly shuts down the socket and
  prints the disconnect confirmation.
- **Connection errors**:
  Verified that starting a client when the server is offline outputs a clean `connection refused`
  error message instead of crashing the program.
- **Unexpected client/server shutdowns**:
  I tried multiple combinations of pressing Ctrl+C in the server and client terminals.
  When I left the client running, and pressed Ctrl+C on the server side, the server
  left the port in use, making restarting the server impossible.
  That's when I added keyboard interrupt handling to ensure that
  cleanup code ran on the server in this case. While the server consistenly detected
  Ctrl+C on the client side as a disconnect, I went ahead and added keyboard interrupt
  handling to the client too to prevent tracebacks from appearing in this case.
  Then I made the client more responsive to disconnects by adding the receiver thread.
  Originally when the server disconnected unexpectedly,
  I could enter messages for a while with no response, until eventually
  a broken pipe exception occurred.
  Now with the thread, the client notices the disconnect immediately.
- **Multiple clients**:
  Launched multiple independent client terminals concurrently to confirm that
  the server handles simultaneous interactions without blocking any of the clients.
