"""秘密情報をログに出すためのマスク処理。"""

import os


def masked_secret(name: str) -> str:
    """秘密鍵の露出を防ぐため、末尾4文字だけを表示する。"""
    value = os.environ.get(name, "")
    if not value:
        return "(未設定)"
    visible = value[-4:] if len(value) > 4 else value
    return "*" * max(len(value) - len(visible), 0) + visible
