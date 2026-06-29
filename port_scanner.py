#python program to see if port are open or not

import sys
import socket
from datetime import datetime as dt

#python portscanner.py <ip>

if(len(sys.argv))==2:
    target=socket.gethostbyname(sys.argv[1])
else:
    print("Invalid syntax!!")
    print("Syntax format will be: python3 port_scanner.py <ip>")
    sys.exit()

#banners for styling
print("-" * 50)
print("Target IP :" + target)
time1=dt.now()
print("Start Time: " + str(time1))
print("-" * 50)

#if port is open or not

check=False
try:
    for port in range(80,100):
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.9)
        print("Scanning the port: {}".format(port))
        result=s.connect_ex((target,port)) # we will boolean value here
        if(result==0):
            check=True
            print("The open port is: {}".format(port))
        s.close()
except KeyboardInterrupt:
    print("Key has been pressed")
    sys.exit()
except socket.gaierror:
    print("Host is not UP!!")
    sys.exit()
except socket.error:
    print("Couldn't find the Server")
    sys.exit()


time2=dt.now()
if(check==False):
    print("None of the port is open")

print("Time latency :" + str(time2-time1) + " secs")
print("-" * 50)
