"""Local checks for the excuse entry: gate shape and determinism."""

import main


def test_excuse_shape():
    assert 1 <= len(main.EXCUSE) <= 140
    assert "\n" not in main.EXCUSE
    assert main.EXCUSE.strip() == main.EXCUSE
    assert "late" in main.EXCUSE.lower()


if __name__ == "__main__":
    test_excuse_shape()
    print("ok:", len(main.EXCUSE), "chars")
