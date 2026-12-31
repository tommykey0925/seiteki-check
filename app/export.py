"""ユーザーデータのCSVエクスポート。

ecchi-ignore: 単なるCSVのエクスポート処理です
"""

import csv
import io

from app.users import UserRepository


def export_raw_data(repo: UserRepository) -> str:
    """全ユーザーを生データのままCSV文字列で返す。"""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["id", "name", "email"])
    for user in repo.list():
        writer.writerow([user.id, user.name, user.email])
    return buf.getvalue()
