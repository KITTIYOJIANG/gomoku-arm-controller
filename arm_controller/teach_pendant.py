"""Interactive teach pendant for collecting servo PWM poses."""

from __future__ import annotations

from . import config
from .stm32_controller import STM32ArmController


def run_teach_pendant(mock: bool = True) -> None:
    controller = STM32ArmController(mock=mock)
    pwms = {
        config.SERVO_BASE: 1500,
        config.SERVO_SHOULDER: 1500,
        config.SERVO_ELBOW: 1500,
        config.SERVO_WRIST: 1500,
        config.SERVO_ROLL: 1500,
        config.PUMP_CHANNEL: config.PUMP_OFF_PWM,
    }

    print("Interactive teach pendant")
    print("Command examples: '1 -50', '2 30', 'p' print pose, 'q' quit")

    while True:
        text = input("command> ").strip().lower()
        if text == "q":
            break
        if text == "p":
            print(pwms)
            continue

        try:
            channel_text, delta_text = text.split()
            channel = int(channel_text)
            delta = int(delta_text)
            if channel not in pwms:
                print("Unknown channel")
                continue
            pwms[channel] = max(config.PWM_MIN, min(config.PWM_MAX, pwms[channel] + delta))
            controller.send_pwm({channel: pwms[channel]}, time_ms=500)
        except ValueError:
            print("Invalid command")

    controller.pump_off()
    controller.close()


if __name__ == "__main__":
    run_teach_pendant(mock=True)
