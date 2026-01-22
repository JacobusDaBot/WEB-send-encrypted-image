import socket
import cv2
import Encrypt
SelfPublicKey,SelfPrivateKey =Encrypt.GeneratePubPrivKeys()
cam = cv2.VideoCapture(0)
HostIP='26.250.128.27'
port = 5000
def CaptureAndSend(client_socket,RecieverPublicKey):
    ret, frame = cam.read()
    if not ret:
        print("failed to grab frame")
    else:
        client_socket.send(Encrypt.Shuffel(bytes((frame)),SelfPrivateKey,RecieverPublicKey)) 
def client_program():
    while True:
        try:   
            client_socket = socket.socket()
            client_socket.connect((HostIP, port))  
            
            while True:
                data = client_socket.recv(1024).decode()        
                if data:
                    RecieverPublicKey=int(data)
                    CaptureAndSend(client_socket,RecieverPublicKey)
            
        except Exception as err:
            print(f"Unexpected {err=}, {type(err)=}")
if __name__ == '__main__':
    client_program()
