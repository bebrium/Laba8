import socket

def main():
    host = '127.0.0.1'
    port = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print("Server is listening on", host, ":", port)
        
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            
            
            data = conn.recv(1024)
            print(f"Received: {data.decode()}")
            
     
            response = "Hello from Python Server!"
            conn.sendall(response.encode())
            print(f"Sent: {response}")

if __name__ == "__main__":
    main()