"""汎用ユーティリティ。"""


def clamp(value: int, low: int, high: int) -> int:
    """value を [low, high] の範囲に収める。"""
    if low > high:
        raise ValueError("low must be <= high")
    return max(low, min(value, high))


def chunk(items: list, size: int):
    """リストを size 個ずつの塊に分割する。"""
    if size <= 0:
        raise ValueError("size must be positive")
    for i in range(0, len(items), size):
        yield items[i : i + size]


def format_duration(seconds: int) -> str:
    """秒数を h:m:s 形式の文字列に整形する。"""
    if seconds < 0:
        raise ValueError("seconds must be non-negative")
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}"
