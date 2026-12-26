import socket
import struct

from ControllerPacket import ControllerPacket
import PIDPacket

class UDPSender:

    def __init__(self, esp32_ip, port=4210):
        self.address = (esp32_ip, port)
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def send_controller(self, controller_packet: ControllerPacket):
        packetBytes = struct.pack(
            "<HHfffB",
            controller_packet.magic,
            controller_packet.throttle,
            controller_packet.roll,
            controller_packet.pitch,
            controller_packet.yawRate,
            controller_packet.flags
        )
        self.socket.sendto(packetBytes, self.address)

    def send_pid(self, pid_packet: PIDPacket):
        packetBytes = struct.pack(
            "<Hfffffffffffffff",
            pid_packet.magic,
            pid_packet.roll_angle_kp,
            pid_packet.roll_angle_ki,
            pid_packet.roll_angle_kd,

            pid_packet.roll_rate_kp,
            pid_packet.roll_rate_ki,
            pid_packet.roll_rate_kd,

            pid_packet.pitch_angle_kp,
            pid_packet.pitch_angle_ki,
            pid_packet.pitch_angle_kd,

            pid_packet.pitch_rate_kp,
            pid_packet.pitch_rate_ki,
            pid_packet.pitch_rate_kd,

            pid_packet.yaw_rate_kp,
            pid_packet.yaw_rate_ki,
            pid_packet.yaw_rate_kd
        )

        self.socket.sendto(packetBytes, self.address)