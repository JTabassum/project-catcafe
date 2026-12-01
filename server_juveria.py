import socket
import threading

names: dict[str, list[str]] = {
    "Food": ["Mochi", "Cookie", "Peaches"],
    "Characters": ["Tom", "Felix", "Garfield"],
    "Misc": ["Pluto", "Clover", "Kat"]
}

class Handler:
    def __init__(self, conn):
        self.conn = conn

    def handle(self):
        try:
            print("Request Started")
            data = self.conn.recv(1024).decode('utf-8')
            if data:
                category = data.strip()
                if category in names:
                    response = ', '.join(names[category])
                else:
                    response = "Invalid category"
                self.conn.sendall(response.encode('utf-8'))
        except Exception as e:
            print(f"Error handling request: {e}")
        finally:
            print("Request Completed")
            self.conn.close()
            
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind(("127.0.0.1", 5000))
    server.listen()

    print("Server is running!")

    while True:
        conn, address = server.accept()
        print(f"Connection from {address}")

        handler = Handler(conn)
        thread = threading.Thread(target=handler.handle)
        thread.start()


if __name__ == "__main__":
    start_server()