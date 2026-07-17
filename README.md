# 海の家 (@uminoie2026) Instagram 自動投稿

GitHub Actions で毎日 **9:00 JST** に `posts/schedule.csv` の当日分を Instagram へ自動投稿する。

## 仕組み

| ファイル | 役割 |
|---|---|
| `post.py` | 当日分の画像＋キャプションを Instagram Graph API で投稿 |
| `posts/schedule.csv` | 投稿予定表（`date,image,caption`） |
| `posts/images/` | 投稿画像の置き場所 |
| `.github/workflows/post.yml` | 毎日9:00 JST＋手動実行ボタン |

画像は `raw.githubusercontent.com` 経由で Instagram に渡すため、**このリポジトリは公開（public）である必要がある**。

## 認証（設定済み）

リポジトリ Secrets（`Settings > Secrets and variables > Actions`）に登録済み：

- `IG_ACCESS_TOKEN` — Facebookページ「コテージ海の家」の**ページアクセストークン（無期限）**
- `IG_USER_ID` — Instagram ビジネスアカウント @uminoie2026 の ID（`17841479681356514`）

ページトークンは長期ユーザートークンから発行した無期限トークンのため、**定期的な更新は不要**。
（万一トークンを失効・再発行した場合は、グラフAPIエクスプローラで「ページアクセストークン → コテージ海の家」を選び直して `IG_ACCESS_TOKEN` を貼り替える）

## 投稿の追加方法

1. 写真を `posts/images/` に置く（例: `2026-07-20.jpg`）
2. `posts/schedule.csv` に行を追加：
   ```
   date,image,caption
   2026-07-20,2026-07-20.jpg,キャプション本文（改行は \n）#海の家 #伊勢志摩
   ```
3. コミットして push すると、その日付の朝9時に自動投稿される

## すぐにテスト投稿する

`Actions > Instagram 自動投稿 > Run workflow`（手動実行ボタン）で当日分を即投稿。
当日の行が無ければ「本日の投稿スケジュールなし」でスキップされる。
