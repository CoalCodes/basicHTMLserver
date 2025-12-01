from socket import *
import sys
portNo = 3476
serverSokka = socket(AF_INET, SOCK_STREAM)
serverSokka.bind(('', portNo))
serverSokka.listen(1)
while True:
    print('Ready to serve...')
    connectionSokka, addr = serverSokka.accept()
    try:
        msgPayload = connectionSokka.recv(1024).decode()
        htmlFileName = msgPayload.split()[1]
        f = open(htmlFileName[1:])
        outputData = f.read()
        connectionSokka.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n".encode())
        for i in range(0, len(outputData)):
            connectionSokka.send(outputData[i].encode())
        connectionSokka.send("\r\n".encode())
        connectionSokka.close()
    except IOError:
        connectionSokka.send("HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\n\r\n".encode())
        connectionSokka.send("<html><head></head><body><h1>Error 404: File Not Found! (check your directory?)</h1></body></html>\r\n".encode())
        connectionSokka.close()
serverSokka.close()
sys.exit()
