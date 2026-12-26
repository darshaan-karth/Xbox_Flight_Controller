import time

class Telemetry:

    def __init__(self):
        self.roll = 0.0

        self.pitch = 0.0
        self.yaw = 0.0
        self.state = 0

        self.gyroX = 0.0
        self.gyroY = 0.0
        self.gyroZ = 0.0

        self.frontLeft = 1000
        self.frontRight = 1000
        self.backLeft = 1000
        self.backRight = 1000

        self.timestamp = 0

    def update_time(self):
        self.timestamp = time.time()

    def is_online(self):
        return (time.time() - self.timestamp) < 1.0


telemetry = Telemetry()