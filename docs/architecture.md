# Architecture

## Goal

This repository controls the robotic arm side of a physical Gomoku robot. It is separated from the host AI/vision project so each part has a clear responsibility.

## Module Split

- `serial_protocol.py`: builds and parses serial commands.
- `coordinate_mapper.py`: maps `(row, col)` board coordinates to robot-space targets.
- `stm32_controller.py`: sends commands to STM32 or prints mock commands.
- `teach_pendant.py`: helps manually tune servo PWM values.
- `cli.py`: provides a simple command-line entry point.

## Processing Flow

```text
board coordinate
  -> validate coordinate
  -> board-to-robot coordinate mapping
  -> target pose generation
  -> PWM command generation
  -> serial transmission or mock print
```

## Current Limitation

The first version uses placeholder kinematics. Real hardware calibration should replace `xyz_to_pwm()` with either a measured lookup table or inverse kinematics.
