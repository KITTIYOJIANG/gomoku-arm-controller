# Commit Plan

## 1. chore: scaffold standalone arm controller repo

Changed:

- Added package structure.
- Added README, `.gitignore`, requirements and docs.

Test:

```bash
python -m arm_controller.cli place --row 7 --col 7 --mock
pytest
```

Git:

```bash
git add .
git commit -m "chore: scaffold standalone arm controller repo"
```

## 2. feat: add STM32 serial protocol helpers

Changed:

- Add high-level place command.
- Add servo PWM command builder.
- Add response parser.

Test:

```bash
pytest tests/test_serial_protocol.py
```

## 3. feat: add coordinate mapper

Changed:

- Add linear board-to-robot coordinate mapping.
- Add tests for center and axis direction.

Test:

```bash
pytest tests/test_coordinate_mapper.py
```

## 4. feat: add mock-mode STM32 controller

Changed:

- Add controller that can run without hardware.
- Add place-stone action sequence.

Test:

```bash
python -m arm_controller.cli place --row 7 --col 7 --mock
```

## 5. docs: add calibration and integration plan

Changed:

- Add hardware calibration plan.
- Add integration boundary with `gomoku-robot`.
