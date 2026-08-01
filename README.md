# RFD868 MAVLink Test Scripts

**Simple scripts to test the link between two RFD868 radios using the MAVLink protocol.**

This was made for the RED rocketry team. The goal is that anyone can test the radios with MAVLink just by following this README and the other docs on the repo.

## Setup and Requirements

**Linux / wsl**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Windows**

If you haven't already, install Python from [python.org](https://python.org/downloads) and check "Add Python to PATH" during installation.

Then run in powershell:
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

If `venv\Scripts\activate` gives an error, run this once in PowerShell as admin:
```powershell
Set-ExecutionPolicy RemoteSigned
```

## Find the serial port first

- **Linux:** `ls /dev/ttyUSB*` or `ls /dev/ttyACM*`

    For some reason on my desktop Linux PC that just doesnt work, so if thats your case as well just plug the radio in, then run: `sudo dmesg | grep tty | tail -5`

Look for a line mentioning `ttyUSB0` or so

- **Windows:** Device Manager --> Ports (COM & LPT)

## How to run this

2 options:

- **Two computers**, one radio each. This is the real test since it replicates the actual wireless link: flight computer on one end, ground station on the other

- **One computer, two terminals**, both radios plugged in: faster for a quick check but the radios end up sitting right next to each other, which isn't representative of real range/RF conditions

**Flight computer side (`fc_sim.py`)**
```bash
# On Linux:
python3 scripts/fc_sim.py --device /dev/ttyUSB0
```

```powershell
# On Windows powershell:
python scripts/fc_sim.py --device \\.\COM8 --baudrate 57600
```

**Ground station side (`gs.py`)**
```bash
# On Linux
python3 scripts/gs.py --device /dev/ttyUSB0
```

```powershell
# On Windows powershell:
python scripts/gs.py --device COM8
```

Replace ttyUSB0 or COM4 with the right serial port

Start `fc_sim.py` first, then `gs.py`. If the link is working you'll see:
```Got heartbeat! System 1, component 1```


## Docs

See: 
- [radio_config.md](docs/radio_config.md) - RFDTools/AT-command parameters to be used

- [serial.md](docs/serial.md) - configuring the radios on Linux without RFDTools (simpler than installing RFDTools via Wine and mapping tty devices to COM ports)

- [wiring.png](docs/wiring.png) - how to wire the radios to the FTDI adapter (from the datasheet)