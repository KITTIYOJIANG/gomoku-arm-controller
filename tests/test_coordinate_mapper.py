from arm_controller.coordinate_mapper import LinearBoardMapper


def test_center_maps_to_origin():
    mapper = LinearBoardMapper(origin_x_mm=0.0, origin_y_mm=120.0)
    assert mapper.board_to_xy(7, 7) == (0.0, 120.0)


def test_column_increases_x():
    mapper = LinearBoardMapper(grid_spacing_mm=22.0)
    center_x, _ = mapper.board_to_xy(7, 7)
    right_x, _ = mapper.board_to_xy(7, 8)
    assert right_x - center_x == 22.0


def test_row_axis_flips_by_default():
    mapper = LinearBoardMapper(grid_spacing_mm=22.0, origin_y_mm=120.0)
    _, center_y = mapper.board_to_xy(7, 7)
    _, upper_y = mapper.board_to_xy(6, 7)
    assert upper_y - center_y == 22.0
