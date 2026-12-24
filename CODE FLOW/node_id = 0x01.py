#TEST TO SEND A COMMAND TO 1 SERVO42D NODE FROM ESP32U

import CAN
RobotNetwork = CAN.CAN(0, tx = 21, rx = 22, bitrate = 500000)

#Servo42D ID's
node_id = 0x01 #node/motor 1

command = 0x30

checksum = (node_id + command) & 0xFF

payload = bytes([command, checksum])

#print (command)
#print (node_id)

#RobotNetwork.send()
#RobotNetwork.recv() 
#RobotNetwork.info() get controller bus info

print(len(payload))
print(payload.hex())
print(len(payload))

#send command to servo42d node
RobotNetwork.send(payload, node_id, timeout = 200)

#receive reply from servo42d node
reply_id, extended, remote, reply_payload = RobotNetwork.recv(timeout = 200)
print("Reply ID:", hex(reply_id))
print("Reply Payload:", reply_payload.hex())
print("Reply Payload Length:", len(reply_payload))
print("Reply Extended:", extended)
print("Reply Remote:", remote)

#if transmission failed, print the status
#print(RobotNetwork.info())