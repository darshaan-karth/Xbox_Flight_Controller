from ControllerPacket import ControllerPacket
from PIDPacket import PIDPacket
from udp_sender import UDPSender
from udp_receiver import ACK_TYPE, TELEMETRY_TYPE, UDPReceiver
from xbox_controller import Controller
from telemetry import telemetry

from web.app import app
from web import pid_manager
import logging

import threading

logging.getLogger('werkzeug').setLevel(logging.ERROR)  # Suppress Flask startup messages

def run_webserver():
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )

controller = Controller()
sender = UDPSender("192.168.1.253")
receiver = UDPReceiver(port=4211)

armed = False

previousA = False
previousY = False

lastPending = False

# Start the Flask web server
threading.Thread(
    target=run_webserver,
    daemon=True
).start()

while controller.controller_connected():
    recv = receiver.receive()

    if recv and recv["type"] == ACK_TYPE:
        if recv["status"] == 0:
            print("\nPID update acknowledged by Arduino.")
            pid_manager.pending_update = False
    
    # Notify once when a new PID update is pending
    if pid_manager.pending_update and not lastPending:
        print("\nPID update pending... Press Y while disarmed to send.")

    lastPending = pid_manager.pending_update

    # Read controller inputs
    throttle, roll, pitch, yaw = controller.get_attitude()

    currentA = controller.a_button_pressed()
    currentY = controller.y_button_pressed()

    # Toggle arm/disarm
    if currentA and not previousA:
        armed = not armed
        print(f"\nDrone {'ARMED' if armed else 'DISARMED'}")

    previousA = currentA

    # Detect a new Y button press
    yPressed = currentY and not previousY
    previousY = currentY

    flags = 0x01 if armed else 0x00

    # Send controller packet
    controller_packet = ControllerPacket(
        magic=0xBEEF,
        throttle=throttle,
        roll=roll,
        pitch=pitch,
        yawRate=yaw,
        flags=flags
    )

    sender.send_controller(controller_packet)

    # Send PID packet only when safe
    if (not armed) and yPressed and pid_manager.pending_update:

        pid_packet = PIDPacket(
            magic=0xBEEF,

            roll_angle_kp=pid_manager.pid["roll_angle_kp"],
            roll_angle_ki=pid_manager.pid["roll_angle_ki"],
            roll_angle_kd=pid_manager.pid["roll_angle_kd"],

            roll_rate_kp=pid_manager.pid["roll_rate_kp"],
            roll_rate_ki=pid_manager.pid["roll_rate_ki"],
            roll_rate_kd=pid_manager.pid["roll_rate_kd"],

            pitch_angle_kp=pid_manager.pid["pitch_angle_kp"],
            pitch_angle_ki=pid_manager.pid["pitch_angle_ki"],
            pitch_angle_kd=pid_manager.pid["pitch_angle_kd"],

            pitch_rate_kp=pid_manager.pid["pitch_rate_kp"],
            pitch_rate_ki=pid_manager.pid["pitch_rate_ki"],
            pitch_rate_kd=pid_manager.pid["pitch_rate_kd"],

            yaw_rate_kp=pid_manager.pid["yaw_rate_kp"],
            yaw_rate_ki=pid_manager.pid["yaw_rate_ki"],
            yaw_rate_kd=pid_manager.pid["yaw_rate_kd"]
        )

        sender.send_pid(pid_packet)

        print("\nPID packet sent!")

        # Don't clear pending_update here.
        # Wait until the Arduino acknowledges the update.

    # Status output
    print(
        f"Throttle: {throttle:4d} | "
        f"Roll: {roll:6.2f}° | "
        f"Pitch: {pitch:6.2f}° | "
        f"Yaw Rate: {yaw:6.2f}°/s | "
        f"{'ARMED' if armed else 'DISARMED'}",

        end="\r"
    )