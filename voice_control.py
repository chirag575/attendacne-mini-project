import subprocess
import os
import sys
import signal
import time

# Import the modified VoiceCommand
from voice_command import VoiceCommand

# Global variable to track the attendance process
attendance_process = None

def start_attendance():
    global attendance_process
    if attendance_process is None or attendance_process.poll() is not None:
        # Start attendance.py
        try:
            attendance_process = subprocess.Popen([sys.executable, "attendance.py"], cwd=os.getcwd())
            print("Attendance system started.")
        except Exception as e:
            print(f"Failed to start attendance: {e}")
    else:
        print("Attendance is already running.")

def stop_attendance():
    global attendance_process
    if attendance_process and attendance_process.poll() is None:
        # Terminate the process
        try:
            if os.name == 'nt':  # Windows
                attendance_process.terminate()
                time.sleep(1)
                if attendance_process.poll() is None:
                    attendance_process.kill()
            else:
                os.kill(attendance_process.pid, signal.SIGTERM)
            attendance_process.wait()
            print("Attendance system stopped.")
        except Exception as e:
            print(f"Failed to stop attendance: {e}")
    else:
        print("Attendance is not running.")
    attendance_process = None

if __name__ == "__main__":
    # Define commands
    commands = {
        "open the attendance": start_attendance,
        "close the attendance": stop_attendance,
    }

    # Initialize voice command with multiple commands
    voice_assistant = VoiceCommand(commands=commands)
    voice_assistant.start_listening()
    print("Voice control activated. Say 'open the attendance' to start, 'close the attendance' to stop.")

    # Keep the script running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        voice_assistant.stop_listening()
        stop_attendance()  # Ensure stopped on exit
        print("Voice control stopped.")
