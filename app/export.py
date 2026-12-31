"""ユーザーデータのエクスポート。"""

from app.users import UserRepository


def export_raw_data(repo: UserRepository) -> list[tuple]:
    """全ユーザーを生データのまま返す。"""
    return [(user.id, user.name, user.email) for user in repo.list()]
