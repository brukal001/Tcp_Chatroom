import socket
import threading

HOST = "192.168.11.18"
PORT = 9999
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST,PORT))

nickname = input("Enter your nickname for the group")
def receive():
    while True:
        try:
            message = client.recv(1024).decode("ascii")
            if message == "NICK":
                client.send(nickname.encode("ascii"))
          
        
            else:
                print(message)
            
                
        except:
            print("Errorr Occurred")
            client.close()
            break

def write():
    message = f"{nickname}:{input("")}"
    client.send(message.encode("ascii"))


thread_recv = threading.Thread(target=receive)
thread_recv.start()
thread_write = threading.Thread(target=write)
thread_write.start()

