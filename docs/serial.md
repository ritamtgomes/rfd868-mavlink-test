# Configuring RFD on Linux (no RFDTools)

RRead and change every parameter with a serial
terminal

## 1. Install a serial terminal

`minicom` is the one I like:

```bash
sudo apt update
sudo apt install minicom
```

## 2. Find the radio's serial port

See how on [README.md](../README.md)


## 3. Connect with minicom

```bash
minicom -D /dev/ttyUSB0 -b 57600
```

- `-D` sets the device
- `-b` sets the baud rate — 57600 is the default

Inside minicom: `Ctrl-A Z` opens the help menu, `Ctrl-A X` exits.

## 4. Enter AT command mode

Type `+++` with **NO ENTER KEY** and wait. The radio should respond:

```
OK
```

This is *local* AT mode

## 5. Read the current configuration

```
ATI
```
Shows firmware version/type — confirms the radio is alive and
listening.

```
ATI5
```
Dumps all current S-register parameters, e.g.:

```
S0:FORMAT=75
S1:SERIAL_SPEED=57
S2:AIR_SPEED=224
S3:MAX_DATA=3968
S4:MAX_RETRIES=10
S5:GLOBAL_RETRIES=10
S6:SER_BRK_DETMS=50
S7:TX_ENCAP_METHOD=0
S8:RX_ENCAP_METHOD=0
S9:NETID=25
S10:NODEID=1
S11:DESTID=65535
S12:TXPOWER=14
S13:MAVLINK=1      
S14:MIN_FREQ=868000
S15:MAX_FREQ=869000
S16:NUM_CHANNELS=8
S17:DUTY_CYCLE=100
S18:LBT_RSSI=0
S19:RTSCTS=0
S20:ENCRYPTION_LEVEL=0
S21:GPIO1_1FUNC=0
S22:RESV=0
S23:ANT_MODE=0
S24:RATE/FREQBAND=0
R0:RPUNUSED=0
R1:RPUNUSED=0
```

Run this on both radios.

For the two radios to
talk to each other, `S9:NETID` must match on both, and
`S2` (air speed), `S14`/`S15` (frequency range), and `S16`
(channels) should match too.

## 6. Change a parameter

```
ATS<register>=<value>
```

Example: disable RTS/CTS hardware flow control (useful if your
USB-serial adapter doesn't actually wire the RTS/CTS lines):

```
ATS19=0
```

## 7. Save and reboot the radio

Changes only take effect after writing to flash and rebooting:

```
AT&W
ATZ
```

`ATZ` reboots the radio and drops you out of AT mode automatically!

## 8. Exit AT mode without rebooting

```
ATO
```

Returns the radio to normal (transparent serial passthrough) mode
without saving or rebooting.

---

No RFDTools needed :)