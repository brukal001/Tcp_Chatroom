import socket
import threading

HOST = "192.168.11.18"
PORT = 9999
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen()
#def OPERATION_MNG():
   # cmd = f"{input("")}"
    #if cmd == "END":
       # server.close()
    #else:
        #server.listen()



clients = []
nicknames = []
ID =[]

def broadcast(message):
    if message == "PRIV":
        for client in clients:
            pass
    for client in clients:
        client.send(message.encode("ascii"))
    

def handle(client):
    while True:
        try:
            message = client.recv(1024).decode("ascii")
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            nickname = nicknames[index]
            broadcast("f{nickname} has left the chat")
            nicknames.remove(nickname)
            client.close()
            break

def receive():

    while True:
        client, addr = server.accept()
        print(f"Connection added at address {addr}")
        client.send('NICK'.encode("ascii"))
        client.send('PRIVATE?'.encode("ascii"))
        nickname = client.recv(1024).decode("ascii")
        print(f"{nickname} added in the chat ")
        nicknames.append(nickname)
        clients.append(client)
      

        broadcast(f"{nickname} joined the chat ")
        print(f"{nickname} is connected to the server")
        
        thread = threading.Thread(target=handle, args=(client,))
        thread.start()


        
       
receive()

