"""Command line interface for Gomoku arm controller."""

from __future__ import annotations

import argparse

from .stm32_controller import STM32ArmController


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Control the Gomoku robotic arm.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    place = subparsers.add_parser("place", help="Place a stone at a board coordinate.")
    place.add_argument("--row", type=int, required=True, help="Board row, 0-based.")
    place.add_argument("--col", type=int, required=True, help="Board column, 0-based.")
    place.add_argument("--port", default="COM5", help="Serial port, for example COM5.")
    place.add_argument("--baudrate", type=int, default=115200)
    place.add_argument("--mock", action="store_true", help="Run without real serial hardware.")

    home = subparsers.add_parser("home", help="Move arm to home posture.")
    home.add_argument("--port", default="COM5")
    home.add_argument("--baudrate", type=int, default=115200)
    home.add_argument("--mock", action="store_true")

    return parser


def main() -> None:
    args = build_parser().parse_args()
    controller = STM32ArmController(
        port=args.port,
        baudrate=args.baudrate,
        mock=args.mock,
    )

    try:
        if args.command == "place":
            controller.place_stone(args.row, args.col)
        elif args.command == "home":
            controller.home()
    finally:
        controller.close()


if __name__ == "__main__":
    main()
