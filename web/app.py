from flask import Flask, render_template, request, jsonify
import web.pid_manager as pid_manager
from telemetry import telemetry

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])

def home():
    if request.method == 'POST':
        # Handle form submission
        for key in pid_manager.pid:
            pid_manager.pid[key] = float(request.form[key])
        
        pid_manager.pending_update = True
        
        print("============== Updated PID ==============")
        for key, value in pid_manager.pid.items():
            print(f"{key}: {value}")
        print("=========================================")

    return render_template('index.html', pid=pid_manager.pid)

@app.route('/telemetry')
def get_telemetry():
    return jsonify({
        "roll": telemetry.roll,
        "pitch": telemetry.pitch,
        "yaw": telemetry.yaw,
        "gyroX": telemetry.gyroX,
        "gyroY": telemetry.gyroY,
        "gyroZ": telemetry.gyroZ,
        "frontLeft": telemetry.frontLeft,
        "frontRight": telemetry.frontRight,
        "backLeft": telemetry.backLeft,
        "backRight": telemetry.backRight,
        "state": telemetry.state,
        "online": telemetry.is_online()
    })

if __name__ == '__main__':
    app.run(
        host = "0.0.0.0",
        port = 5000,
        debug = True
    )