# 海の家 (@uminoie) Instagram 自動投稿

GitHub Actions で毎日 **9:00 JST** に `posts/schedule.csv` の当日分を Instagram へ自動投稿する。

## 仕組み

| ファイル | 役割 |
|---|---|
| `post.py` | 当日分の画像＋キャプションを Instagram Graph API で投稿 |
| `refresh_token.py` | 長期トークンを月次で自動更新（失効60日を50日で先回り） |
| `posts/schedule.csv` | 投稿予定表（`date,image,caption`） |
| `posts/images/` | 投稿画像の置き場所 |
| `.github/workflows/post.yml` | 毎日9:00 JST＋手動実行ボタン |
| `.github/workflows/refresh-token.yml` | 月次トークン更新 |

画像は `raw.githubusercontent.com` 経由で Instagram に渡すため、**このリポジトリは公開（public）である必要がある**。

## 稼働までの残り手順

### 1. リポジトリ Secrets を登録（値の入力はオーナーが行う）

`Settings > Secrets and variables > Actions` で3つ登録：

- `IG_ACCESS_TOKEN` — Meta で発行した長期アクセストークン
- `IG_USER_ID` — Instagram ビジネスアカウントの ID
- `GH_PAT` — `secrets:write` 権限付きの GitHub Personal Access Token（トークン自動更新用）

### 2. 投稿コンテンツを入れる

- 写真を `posts/images/` に置く（例: `2026-07-20.jpg`）
- `posts/schedule.csv` に行を追加：
  ```
  date,image,caption
  2026-07-20,2026-07-20.jpg,キャプション本文（改行は \n）#海の家 #伊勢志摩
  ```

### 3. テスト投稿

`Actions > Instagram 自動投稿 > Run workflow`（手動実行ボタン）で当日分を即投稿して動作確認。
当日の行が無ければ「本日の投稿スケジュールなし」でスキップされる。
