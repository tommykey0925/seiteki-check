# user-store

![seiteki-check](https://github.com/tommykey0925/user-store/actions/workflows/seiteki-check.yml/badge.svg)

SQLite を使った小さなユーザー管理ライブラリです。Python 標準ライブラリだけで動作し、外部依存はありません。

## 使い方

```python
from app.users import UserRepository

repo = UserRepository("users.db")

alice = repo.create("Alice", "alice@example.com")
print(alice.id, alice.name, alice.email)

print(repo.get(alice.id))
print(repo.list())
```

### ユーティリティ

```python
from app.utils import clamp, format_duration

clamp(15, 0, 10)        # 10
format_duration(3661)   # "1:01:01"
```

## テスト

```bash
pytest
```

## CI

Pull Request では GitHub Actions の `seiteki-check` ワークフローが実行されます。
判定用のプロンプトは [`prompt.txt`](prompt.txt) にあります。

## ライセンス

MIT

## マージ方針

- `main` へのマージは squash merge を推奨します。
- レビューは1名以上必須です。
- チェックが失敗している PR はマージしないでください。
