"""Coordinate mapping between Gomoku board cells and robot-space targets."""

from __future__ import annotations

from dataclasses import dataclass

from . import config
from .serial_protocol import validate_coordinate


@dataclass(frozen=True)
class RobotTarget:
    x_mm: float
    y_mm: float
    z_mm: float


@dataclass
class LinearBoardMapper:
    """Simple linear mapper for the first hardware prototype.

    This maps the center cell `(7, 7)` to the configured board origin. Rows
    increase downward in the image/board matrix, while robot Y can be adjusted
    by flipping row direction if needed.
    """

    board_size: int = config.BOARD_SIZE
    grid_spacing_mm: float = config.GRID_SPACING_MM
    center_row: int = config.CENTER_ROW
    center_col: int = config.CENTER_COL
    origin_x_mm: float = config.BOARD_ORIGIN_X_MM
    origin_y_mm: float = config.BOARD_ORIGIN_Y_MM
    flip_row_axis: bool = True

    def board_to_xy(self, row: int, col: int) -> tuple[float, float]:
        if not validate_coordinate(row, col, self.board_size):
            raise ValueError(f"Board coordinate out of range: ({row}, {col})")

        x_mm = self.origin_x_mm + (col - self.center_col) * self.grid_spacing_mm
        row_delta = self.center_row - row if self.flip_row_axis else row - self.center_row
        y_mm = self.origin_y_mm + row_delta * self.grid_spacing_mm
        return round(x_mm, 2), round(y_mm, 2)

    def board_to_target(self, row: int, col: int, z_mm: float) -> RobotTarget:
        x_mm, y_mm = self.board_to_xy(row, col)
        return RobotTarget(x_mm=x_mm, y_mm=y_mm, z_mm=round(float(z_mm), 2))
