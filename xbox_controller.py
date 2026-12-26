import pygame

# -----------------------------
# Controller Configuration
# -----------------------------

MAX_ROLL_ANGLE = 20.0        # degrees
MAX_PITCH_ANGLE = 20.0       # degrees
MAX_YAW_RATE = 90.0          # degrees/sec

MIN_THROTTLE = 1000          # ESC PWM
MAX_THROTTLE = 1600 #the actual max throttle is 2000, but we limit it to 1200 for safety

# -----------------------------
# Helper Functions
# -----------------------------

def map_range(value, in_min, in_max, out_min, out_max):
    """Linearly maps one range to another."""
    return (value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min


def apply_deadband(value, deadband=0.05):
    """Ignore small joystick movements around center."""
    if abs(value) < deadband:
        return 0.0
    return value

# -----------------------------
# Controller Class
# -----------------------------

class Controller:
    def __init__(self):
        pygame.init()
        pygame.joystick.init()

        if pygame.joystick.get_count() == 0:
            print("No controller detected.")
            quit()

        self.controller = pygame.joystick.Joystick(0)
        self.controller.init()

        print("-----------------------------------")
        print("Controller Connected")
        print(self.controller.get_name())
        print("-----------------------------------")

    def get_raw_axis(self, axis):
        pygame.event.pump()

        # Read raw joystick values (-1 to +1)
        left_x  = apply_deadband(self.controller.get_axis(0))
        left_y  = apply_deadband(self.controller.get_axis(1))

        right_x = apply_deadband(self.controller.get_axis(2))
        right_y = apply_deadband(self.controller.get_axis(3))

        return left_x, left_y, right_x, right_y
        
    
    def get_attitude(self):
        left_x, left_y, right_x, right_y = self.get_raw_axis(0)

        # Left stick up increases throttle
        throttle = int(map_range(-left_y, -1.0, 1.0, MIN_THROTTLE, MAX_THROTTLE))

        # Desired roll angle (degrees)
        roll_setpoint = right_x * MAX_ROLL_ANGLE

        # Desired pitch angle (degrees)
        pitch_setpoint = -right_y * MAX_PITCH_ANGLE

        # Desired yaw rate (degrees/sec)
        yaw_rate_setpoint = left_x * MAX_YAW_RATE

        return throttle, roll_setpoint, pitch_setpoint, yaw_rate_setpoint
    
    def controller_connected(self):
        return pygame.joystick.get_count() > 0
    
    def a_button_pressed(self):
        pygame.event.pump()
        return self.controller.get_button(0)  # A button is usually button 0
    
    def y_button_pressed(self):
        pygame.event.pump()
        return self.controller.get_button(3)