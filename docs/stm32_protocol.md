# STM32 Protocol

## Host and STM32 Responsibilities

Host PC:

- Receives the target Gomoku board coordinate.
- Maps board coordinates to robot targets.
- Generates servo PWM commands or high-level place commands.
- Sends commands over serial.

STM32:

- Receives serial commands.
- Drives servos, pump and end effector.
- Optionally returns command status.

## High-Level Place Command

Planned firmware command:

```text
P x y\n
```

Example:

```text
P 7 7\n
```

Success response:

```text
OK 7 7\n
```

Error responses:

```text
ERR OUT_OF_RANGE\n
ERR ARM_BUSY\n
ERR MOVE_FAILED\n
ERR SERIAL_ERROR\n
```

## Current Servo PWM Command

Current practical command format:

```text
{#000P1500T1000!#001P1500T1000!}\r\n
```

Meaning:

- `#000`: servo channel 0
- `P1500`: target PWM
- `T1000`: move time in milliseconds

## Future Commands

- `HOME`
- `PUMP ON`
- `PUMP OFF`
- `STOP`
- `CALIBRATE`
- `STATUS`
