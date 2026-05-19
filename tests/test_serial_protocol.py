from arm_controller.serial_protocol import (
    build_place_command,
    build_pwm_command,
    parse_response,
    validate_coordinate,
)


def test_validate_coordinate():
    assert validate_coordinate(0, 0)
    assert validate_coordinate(14, 14)
    assert not validate_coordinate(-1, 0)
    assert not validate_coordinate(15, 7)


def test_build_place_command():
    assert build_place_command(7, 7) == "P 7 7\n"


def test_build_pwm_command():
    assert build_pwm_command({0: 1500, 1: 2600}, time_ms=1000) == "{#000P1500T1000!#001P2500T1000!}\r\n"


def test_parse_response():
    ok = parse_response("OK 7 7\n")
    assert ok.ok
    assert ok.row == 7
    assert ok.col == 7

    err = parse_response("ERR ARM_BUSY\n")
    assert not err.ok
    assert err.code == "ARM_BUSY"
