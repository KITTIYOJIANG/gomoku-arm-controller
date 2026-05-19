# Gomoku Arm Controller

Gomoku Arm Controller is a standalone Python control layer for the robotic arm used in a physical Gomoku robot system. It receives abstract board coordinates such as `(row=7, col=7)`, maps them to robot-space coordinates, builds STM32-compatible motion commands, and supports both mock-mode testing and real serial communication.

This repository is intentionally separated from the Gomoku AI / vision host project. The host system decides *where* to place a stone; this controller decides *how* the robotic arm should execute the placement.

## System Boundary

```text
gomoku-robot host project
  camera -> board matrix -> AI decision -> board coordinate
                                      |
                                      v
gomoku-arm-controller
  board coordinate -> robot coordinate -> PWM / STM32 command -> arm motion
```

## Current Status

- Board coordinate validation
- Linear board-to-robot coordinate mapping
- STM32 serial command builder
- Mock mode for development without hardware
- Basic place-stone action sequence
- Interactive teach pendant draft
- Unit tests for protocol and coordinate mapping

## Roadmap

- Add calibrated coordinate mapping from measured board points
- Add real inverse kinematics or measured pose lookup table
- Add homing, pump control, emergency stop and calibration commands
- Add serial response parsing for STM32 firmware feedback
- Integrate with `gomoku-robot` through a small command API

## Quick Start

Install dependencies:

```bash
pip install -r requirements.txt
```

Run in mock mode:

```bash
python -m arm_controller.cli place --row 7 --col 7 --mock
```

Run unit tests:

```bash
pytest
```

## Project Structure

```text
gomoku-arm-controller/
├─ README.md
├─ requirements.txt
├─ .gitignore
├─ arm_controller/
│  ├─ __init__.py
│  ├─ cli.py
│  ├─ config.py
│  ├─ coordinate_mapper.py
│  ├─ serial_protocol.py
│  ├─ stm32_controller.py
│  └─ teach_pendant.py
├─ docs/
│  ├─ architecture.md
│  ├─ stm32_protocol.md
│  └─ calibration_plan.md
└─ tests/
   ├─ test_coordinate_mapper.py
   └─ test_serial_protocol.py
```

## Resume Description

Built an independent robotic arm control layer for a physical Gomoku robot system, including board-to-robot coordinate mapping, STM32 serial command generation, mock-mode testing, and a modular control interface for future vision-guided placement.
