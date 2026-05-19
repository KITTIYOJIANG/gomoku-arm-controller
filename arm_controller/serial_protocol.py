"""STM32 serial protocol helpers.

The current board uses servo-style PWM commands such as:
    {#000P1500T1000!#001P1500T1000!}

The high-level Gomoku protocol can also use simple board commands:
    P 7 7
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from . import config


@dataclass(frozen=True)
class ProtocolResponse:
    ok: bool
    code: str
    row: int | None = None
    col: int | None = None
    raw: str = ""


def validate_coordinate(row: int, col: int, board_size: int = config.BOARD_SIZE) -> bool:
    return 0 <= row < board_size and 0 <= col < board_size


def build_place_command(row: int, col: int) -> str:
    """Build a high-level place command for future STM32 firmware support."""
    if not validate_coordinate(row, col):
        raise ValueError(f"Board coordinate out of range: ({row}, {col})")
    return f"P {row} {col}\n"


def clamp_pwm(value: int) -> int:
    return max(config.PWM_MIN, min(config.PWM_MAX, int(value)))


def build_pwm_command(servo_pwms: Dict[int, int], time_ms: int = 1000) -> str:
    """Build a multi-servo command for common STM32 servo controller firmware."""
    if not servo_pwms:
        raise ValueError("servo_pwms cannot be empty")
    safe_time = max(0, int(time_ms))
    parts = []
    for channel, pwm in sorted(servo_pwms.items()):
        if channel < 0:
            raise ValueError(f"Invalid servo channel: {channel}")
        parts.append(f"#{channel:03d}P{clamp_pwm(pwm):04d}T{safe_time:04d}!")
    return "{" + "".join(parts) + "}\r\n"


def parse_response(response: str) -> ProtocolResponse:
    raw = response
    text = response.strip()
    parts = text.split()
    if not parts:
        return ProtocolResponse(ok=False, code="EMPTY_RESPONSE", raw=raw)

    if parts[0] == "OK":
        row = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None
        col = int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else None
        return ProtocolResponse(ok=True, code="OK", row=row, col=col, raw=raw)

    if parts[0] == "ERR":
        code = parts[1] if len(parts) > 1 else "UNKNOWN_ERROR"
        return ProtocolResponse(ok=False, code=code, raw=raw)

    return ProtocolResponse(ok=False, code="UNRECOGNIZED_RESPONSE", raw=raw)
