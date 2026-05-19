"""STM32 robotic arm controller with mock-mode support."""

from __future__ import annotations

import time
from typing import Dict, List

try:
    import serial
except ImportError:  # pragma: no cover - tested through mock mode by default
    serial = None

from . import config
from .coordinate_mapper import LinearBoardMapper, RobotTarget
from .serial_protocol import build_pwm_command, validate_coordinate


class STM32ArmController:
    def __init__(
        self,
        port: str = config.SERIAL_PORT,
        baudrate: int = config.SERIAL_BAUDRATE,
        mock: bool = True,
        mapper: LinearBoardMapper | None = None,
    ) -> None:
        self.port = port
        self.baudrate = baudrate
        self.mock = mock
        self.mapper = mapper or LinearBoardMapper()
        self.serial_conn = None
        self.sent_commands: List[str] = []

        if not self.mock:
            self.connect()

    def connect(self) -> None:
        if serial is None:
            raise RuntimeError("pyserial is not installed. Install requirements.txt first.")
        self.serial_conn = serial.Serial(self.port, self.baudrate, timeout=1)
        time.sleep(2)

    def close(self) -> None:
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()

    def send_pwm(self, servo_pwms: Dict[int, int], time_ms: int = 1000) -> str:
        command = build_pwm_command(servo_pwms, time_ms=time_ms)
        self.sent_commands.append(command)

        if self.mock:
            print(f"[MOCK TX] {command.strip()}")
            return command

        if not self.serial_conn:
            raise RuntimeError("Serial connection is not open.")
        self.serial_conn.write(command.encode("utf-8"))
        return command

    def move_to_target(self, target: RobotTarget, time_ms: int = 1000) -> str:
        pwms = self.xyz_to_pwm(target.x_mm, target.y_mm, target.z_mm)
        return self.send_pwm(pwms, time_ms=time_ms)

    def xyz_to_pwm(self, x_mm: float, y_mm: float, z_mm: float) -> Dict[int, int]:
        """Placeholder kinematics for the first independent repo version.

        Replace this with measured pose lookup or inverse kinematics after
        calibration. Keeping it explicit prevents the project from pretending
        the physical arm is fully solved before real testing.
        """
        _ = (x_mm, y_mm, z_mm)
        return {
            config.SERVO_BASE: 1500,
            config.SERVO_SHOULDER: 1500,
            config.SERVO_ELBOW: 1500,
            config.SERVO_WRIST: 1500,
        }

    def pump_on(self) -> str:
        return self.send_pwm({config.PUMP_CHANNEL: config.PUMP_ON_PWM}, time_ms=300)

    def pump_off(self) -> str:
        return self.send_pwm({config.PUMP_CHANNEL: config.PUMP_OFF_PWM}, time_ms=300)

    def home(self) -> None:
        self.send_pwm(
            {
                config.SERVO_BASE: 1500,
                config.SERVO_SHOULDER: 1500,
                config.SERVO_ELBOW: 1500,
                config.SERVO_WRIST: 1500,
                config.SERVO_ROLL: 1500,
                config.PUMP_CHANNEL: config.PUMP_OFF_PWM,
            },
            time_ms=1000,
        )

    def place_stone(self, row: int, col: int) -> None:
        if not validate_coordinate(row, col):
            raise ValueError(f"Board coordinate out of range: ({row}, {col})")

        print(f"[ARM] place_stone(row={row}, col={col}, mock={self.mock})")
        hover = self.mapper.board_to_target(row, col, config.Z_HOVER_MM)
        place = self.mapper.board_to_target(row, col, config.Z_PLACE_MM)

        self.move_to_target(hover, time_ms=1000)
        self.move_to_target(place, time_ms=800)
        self.pump_off()
        self.move_to_target(hover, time_ms=800)
