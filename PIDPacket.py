from dataclasses import dataclass

@dataclass
class PIDPacket:
    magic: int
    roll_angle_kp: float
    roll_angle_ki: float
    roll_angle_kd: float

    roll_rate_kp: float
    roll_rate_ki: float
    roll_rate_kd: float

    pitch_angle_kp: float
    pitch_angle_ki: float
    pitch_angle_kd: float

    pitch_rate_kp: float
    pitch_rate_ki: float
    pitch_rate_kd: float

    yaw_rate_kp: float
    yaw_rate_ki: float
    yaw_rate_kd: float