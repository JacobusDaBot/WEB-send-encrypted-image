import random
import math
import sys
G = 71

N =sys.maxsize* 7809356576809509573609874689576897365487536545894358723468

def GeneratePubPrivKeys():
    HalfN =math.floor( N / 2)
    PrivateKey =(random.randint(G, HalfN) + random.randint(G, HalfN))     
    PublicKey = pow(G,PrivateKey,N )   
    
    return [str(PublicKey),str(PrivateKey)]
''''PublicKey1,PrivateKey1 =GeneratePubPrivKeys()
print(PublicKey1)
print(PrivateKey1)
PublicKey2,PrivateKey2 =GeneratePubPrivKeys()
print(PublicKey2)
print(PrivateKey2)'''



def UnShuffel(input,SenderPublic,RecieverPrivate):
    key =pow(SenderPublic, RecieverPrivate,N)
    ReturnValu = ''
    iHkey=str(key)[::-1]
    icount = 0
    for  x in input:
        iplace1 = int(iHkey[icount])
        iplace2 = int(iHkey[-icount])
        intvalue = chr(ord(x)+iplace1-iplace2)
        ReturnValu+=(intvalue)

        icount+=1
        if (icount == len(iHkey)):
            icount = 0     
    return ReturnValu
 
 
def Shuffel(input,SenderPrivate,RecieverPublic):
    key =pow(RecieverPublic, SenderPrivate,N)    
    ReturnValu = ''    
    iHkey=str(key)[::-1]
    icount = 0
    for x in input:    
       
        iplace1 = int(iHkey[icount])
        iplace2 = int(iHkey[-icount])
        intvalue = chr(ord(x)-iplace1+iplace2)
        ReturnValu+=(intvalue)

        icount+=1
        if (icount == len(iHkey)):
            icount = 0     
    return ReturnValu
    
    
''''encrypted = Shuffel("sdfgsg",PrivateKey1,PublicKey2)
print(encrypted)   
decrypted = UnShuffel(encrypted,PublicKey1,PrivateKey2)
print(decrypted) 
while True:
    a="'"'''