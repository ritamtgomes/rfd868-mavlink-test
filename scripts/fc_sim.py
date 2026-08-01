"""Flight computer simulator — sends heartbeats"""

from pymavlink import mavutil
from argparse import ArgumentParser
import time

parser = ArgumentParser(description=__doc__)
parser.add_argument("--device", required=True, help="serial port (e.g. /dev/ttyUSB0 or COM4)")
parser.add_argument("--baudrate", type=int, default=57600)
args = parser.parse_args()

master = mavutil.mavlink_connection(args.device, baud=args.baudrate, source_system=1, rtscts=False)

print(f"Sending heartbeats on {args.device} at {args.baudrate} baud. Ctrl+C to stop.")

while True:
    master.mav.heartbeat_send(
        mavutil.mavlink.MAV_TYPE_ROCKET,
        mavutil.mavlink.MAV_AUTOPILOT_GENERIC,
        0, 0, 0
    )
    print("Heartbeat sent")
    time.sleep(1)
