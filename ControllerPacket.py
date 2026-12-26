from dataclasses import dataclass

@dataclass
class ControllerPacket:
    magic: int
    throttle: int
    roll: float
    pitch: float
    yawRate: float
    flags: int