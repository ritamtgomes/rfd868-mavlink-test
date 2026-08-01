"""Ground control station — receives and prints MAVLink messages."""
from pymavlink import mavutil
from argparse import ArgumentParser

parser = ArgumentParser(description=__doc__)
parser.add_argument("--device", required=True, help="serial port (e.g. /dev/ttyUSB0 or COM4)")
parser.add_argument("--baudrate", type=int, default=57600)
args = parser.parse_args()

master = mavutil.mavlink_connection(args.device, baud=args.baudrate, source_system=255, rtscts=False)

print(f"Listening on {args.device} at {args.baudrate} baud...")
print("Waiting for heartbeat from flight computer...")

master.wait_heartbeat()
print(f"Got heartbeat! System {master.target_system}, component {master.target_component}")
print("Listening for messages — Ctrl+C to stop.\n")

while True:
    msg = master.recv_match(blocking=True, timeout=5)
    if msg is None:
        print("-- timeout, no message received --")
        continue
    if msg.get_type() != "BAD_DATA":
        print(msg)

# see https://github.com/ArduPilot/pymavlink/blob/master/examples/mavtester.py