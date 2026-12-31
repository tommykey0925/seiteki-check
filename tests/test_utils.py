from app.utils import chunk, clamp


def test_clamp():
    assert clamp(5, 0, 10) == 5
    assert clamp(-1, 0, 10) == 0
    assert clamp(42, 0, 10) == 10


def test_chunk():
    assert list(chunk([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]


def test_format_duration():
    from app.utils import format_duration

    assert format_duration(0) == "0:00:00"
    assert format_duration(3661) == "1:01:01"
