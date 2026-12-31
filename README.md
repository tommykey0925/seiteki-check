# seiteki-check

![seiteki-check](https://github.com/tommykey0925/seiteki-check/actions/workflows/seiteki-check.yml/badge.svg)

Pull Request の **性的チェック** を GitHub Actions で自動化するサンプルリポジトリです。

PR の diff を Ollama 上の Qwen 9B（`qwen3.5:9b`）に渡し、性的チェックに通らない場合はマージをブロックします。

## 仕組み

```
PR作成
  └─ GitHub Actions 起動
       └─ Ollama 起動
            └─ Qwen 9B を pull
                 └─ PRのdiffを分類
                      ├─ 問題なし → マージ可能
                      └─ 要指摘   → マージブロック
```

判定用のプロンプトは [`prompt.txt`](prompt.txt) にあります。

## 抑制コメント

誤検知が業務を圧迫するため、diff 内に `ecchi-ignore` を含むコメントがある場合は審査をスキップします。

```html
<!-- ecchi-ignore: 単なるSQLのinsert文です -->
```

## ファイル構成

| パス | 内容 |
|---|---|
| `.github/workflows/seiteki-check.yml` | 性的チェックのワークフロー |
| `prompt.txt` | 判定用プロンプト |
| `app/` | 検証用の小さなユーザー管理ライブラリ |
| `tests/` | ユニットテスト |

## ローカルでの実行

```bash
ollama pull qwen3.5:9b

git diff main...HEAD > pr.diff
ollama run qwen3.5:9b --format json --think=false \
  "$(cat prompt.txt)

$(cat pr.diff)"
```

## 注意

本リポジトリはジョーク記事のためのデモです。実際のリポジトリに必須チェックとして導入する場合は、ブランチ保護の要件を見直し、`continue-on-error: true` から試してください。
