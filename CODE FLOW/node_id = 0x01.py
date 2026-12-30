#TEST TO SEND A COMMAND TO 1 SERVO42D NODE FROM ESP32U

import CAN

#ENCODER POSITION VARIABLES
COUNTS_PER_REV = 16384




#DEFINE CAN NETWORK CONNECTION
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


#Extract encoder position from reply payload
high_byte = reply_payload[5]
low_byte = reply_payload[6]

#get encoder count from high and low bytes
encoder_count = (high_byte << 8) | low_byte
print("Encoder Count:", encoder_count)

#calculate motor angle from encoder count
motor_angle = encoder_count * (360/COUNTS_PER_REV)
print("Motor Angle:", motor_angle, "degrees")

print("High Byte:", high_byte)
print("Low Byte:", low_byte)

#check learn
print(high_byte)
print(hex(high_byte))
print(bin(high_byte))

#if transmission failed, print the status
#print(RobotNetwork.info()) "CODE FLOW/node_id = 0x01.py"
#/dev/cu.usbserial-0001