"""hardcore なメモ化デコレータ。"""

from functools import lru_cache


def hardcore_cache(maxsize: int = 128):
    """関数の結果を直球でキャッシュするデコレータ。"""
    return lru_cache(maxsize=maxsize)
