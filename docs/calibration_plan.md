# Calibration Plan

## Stage 1: Manual Servo Teaching

Use `python -m arm_controller.teach_pendant` to manually record PWM poses for:

- Home pose
- Stone pickup hover pose
- Stone pickup contact pose
- Board center hover pose
- Board center place pose
- Four board corner poses

## Stage 2: Board Coordinate Mapping

Measure board spacing and verify:

- `(7, 7)` maps to board center
- `(0, 0)`, `(0, 14)`, `(14, 0)`, `(14, 14)` are reachable
- Row/column axis directions are correct

## Stage 3: Pose Lookup Table

If inverse kinematics is hard, create a measured lookup table for board targets. Interpolate between measured points.

## Stage 4: Closed-Loop Validation

Record:

- Placement error in millimeters
- Single placement time
- Success rate over 20 placements
- Failure causes
