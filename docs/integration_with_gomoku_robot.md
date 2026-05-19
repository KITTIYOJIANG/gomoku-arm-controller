# Integration with gomoku-robot

The host repository `gomoku-robot` should not contain low-level servo motion logic. Its responsibility is to decide the target board coordinate.

## Recommended Boundary

`gomoku-robot` outputs:

```python
row, col = 7, 7
```

`gomoku-arm-controller` consumes:

```bash
python -m arm_controller.cli place --row 7 --col 7 --mock
```

Later, the two projects can communicate through:

- Python package import
- subprocess command
- serial command
- socket / REST API
- ROS2 service

## Short-Term Integration Option

For early testing, keep them separate and call the arm repo CLI from the host project only after AI returns a move.

Example:

```bash
python -m arm_controller.cli place --row 7 --col 7 --mock
```

When hardware is ready:

```bash
python -m arm_controller.cli place --row 7 --col 7 --port COM5
```

## Long-Term Integration Option

Expose a ROS2 service:

```text
/place_stone
request: row, col
response: ok, message
```

This makes the system easier to explain as a real robotics architecture.
