import socket
import time

# server IP address and port
HOST, PORT = '127.0.0.1', 50007
DATA_SIZE = 1024

#send the message to server and receving message from server
def event(player_num, event):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT)) # blocking
        print(f'PLayer {player_num} connected')
        time.sleep(5)
        message=str(player_num)+','+event
        client.sendall(message.encode())
        reply = client.recv(DATA_SIZE) # blocking
        print(f'Server response: {reply.decode()}')