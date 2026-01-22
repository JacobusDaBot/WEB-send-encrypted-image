
import socket
import cv2
import numpy as np
from PIL import Image
import Encrypt
HostIP='26.250.128.27'
port = 5000
rows = 480
cols = 640

def server_program():
    SelfPublicKey,SelfPrivateKey =Encrypt.GeneratePubPrivKeys()
    print(SelfPublicKey)
    print(SelfPrivateKey)
    while True:
        try:   
            server_socket = socket.socket()  
            server_socket.bind((HostIP, port))  
            server_socket.listen(2)
            conn, address = server_socket.accept() 
            print("Connection from: " + str(address))
            conn.send(SelfPublicKey.encode())
            while True:    
                data = conn.recv(5840000)           
                if not data:            
                    print("no data")                
                else:                           
                    newdata =  np.frombuffer(data, dtype=np.uint8).reshape(rows,cols,3)
                    newdata =  cv2.cvtColor(newdata, cv2.COLOR_BGR2RGB)                
                    pilImage = Image.fromarray(newdata,mode="RGB")
                    im1 = pilImage.save("geeks.png")                   
                conn.send(SelfPublicKey.encode())
                print(SelfPublicKey)
        except Exception as err:
                    print(f"Unexpected {err=}, {type(err)=}")
if __name__ == '__main__':
    server_program()
