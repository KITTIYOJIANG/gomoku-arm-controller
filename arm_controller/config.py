"""Default hardware and board configuration.

These values are intentionally conservative placeholders. Calibrate them with
real measurements before running the arm near the physical board.
"""

SERIAL_PORT = "COM5"
SERIAL_BAUDRATE = 115200

BOARD_SIZE = 15
GRID_SPACING_MM = 22.0
CENTER_ROW = 7
CENTER_COL = 7

BOARD_ORIGIN_X_MM = 0.0
BOARD_ORIGIN_Y_MM = 120.0

Z_HOVER_MM = 80.0
Z_PLACE_MM = 12.0

PWM_MIN = 500
PWM_MAX = 2500

SERVO_BASE = 0
SERVO_SHOULDER = 1
SERVO_ELBOW = 2
SERVO_WRIST = 3
SERVO_ROLL = 4
PUMP_CHANNEL = 5

PUMP_ON_PWM = 2500
PUMP_OFF_PWM = 500
