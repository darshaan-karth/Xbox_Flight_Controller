import socket
import struct
from telemetry import telemetry

ACK_MAGIC = 0xBEEF
TELEMETRY_MAGIC = 0xCAFE

ACK_TYPE = 1
TELEMETRY_TYPE = 2

class UDPReceiver:

    def __init__(self, port=4211):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.bind(("0.0.0.0", port))
        self.socket.settimeout(0.1)  # Set a timeout for receiving data

    def receive(self):
        try:
            data, addr = self.socket.recvfrom(64)

        except socket.timeout:
            return None

        if len(data) == 4:
            magic, packet_type, status = struct.unpack("<HBB", data)

            if magic != ACK_MAGIC:
                return None
            
            return {
                "type": packet_type,
                "status": status
            }
        elif len(data) == 36:
            magic, packet_type, state, roll, pitch, yaw, gyroX, gyroY, gyroZ, frontLeft, frontRight, backLeft, backRight = struct.unpack("<HBBffffffHHHH", data)

            if magic != TELEMETRY_MAGIC:
                return None
            
            if packet_type != TELEMETRY_TYPE:
                return None
            
            telemetry.roll = roll
            telemetry.pitch = pitch
            telemetry.yaw = yaw

            telemetry.gyroX = gyroX
            telemetry.gyroY = gyroY
            telemetry.gyroZ = gyroZ

            telemetry.state = state

            telemetry.frontLeft = frontLeft
            telemetry.frontRight = frontRight
            telemetry.backLeft = backLeft
            telemetry.backRight = backRight

            telemetry.update_time()

            return {"type":packet_type}
        else:
            return None