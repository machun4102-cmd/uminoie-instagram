"""
Instagram 自動投稿スクリプト
海の家 (@uminoie) 用

実行: GitHub Actions が毎日指定時刻に自動実行
"""

import os
import csv
import time
import requests
from datetime import datetime, timezone, timedelta


# --- 設定 ---
ACCESS_TOKEN = os.environ["IG_ACCESS_TOKEN"]
IG_USER_ID   = os.environ["IG_USER_ID"]
REPO_OWNER   = os.environ["REPO_OWNER"]
REPO_NAME    = os.environ["REPO_NAME"]
BRANCH       = os.environ.get("BRANCH", "main")
SCHEDULE_CSV = "posts/schedule.csv"


def get_today_post() -> dict | None:
    """本日の投稿データを schedule.csv から取得"""
    jst = timezone(timedelta(hours=9))
    today = datetime.now(jst).strftime("%Y-%m-%d")

    with open(SCHEDULE_CSV, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["date"].strip() == today:
                return row
    return None


def create_media_container(image_url: str, caption: str) -> str:
    """Step 1: メディアコンテナを作成して container_id を返す"""
    resp = requests.post(
        f"https://graph.facebook.com/v21.0/{IG_USER_ID}/media",
        data={
            "image_url": image_url,
            "caption": caption,
            "access_token": ACCESS_TOKEN,
        },
    )
    resp.raise_for_status()
    container_id = resp.json()["id"]
    print(f"[1/2] コンテナ作成OK: {container_id}")
    return container_id


def wait_until_ready(container_id: str, max_wait: int = 60) -> None:
    """コンテナの処理が完了するまで待機（最大 max_wait 秒）"""
    for _ in range(max_wait // 5):
        resp = requests.get(
            f"https://graph.facebook.com/v21.0/{container_id}",
            params={"fields": "status_code", "access_token": ACCESS_TOKEN},
        )
        resp.raise_for_status()
        status = resp.json().get("status_code")
        if status == "FINISHED":
            return
        if status == "ERROR":
            raise RuntimeError(f"コンテナ処理エラー: {resp.json()}")
        time.sleep(5)
    raise TimeoutError("コンテナの準備がタイムアウトしました")


def publish_media(container_id: str) -> str:
    """Step 2: コンテナを公開して post_id を返す"""
    resp = requests.post(
        f"https://graph.facebook.com/v21.0/{IG_USER_ID}/media_publish",
        data={
            "creation_id": container_id,
            "access_token": ACCESS_TOKEN,
        },
    )
    resp.raise_for_status()
    post_id = resp.json()["id"]
    print(f"[2/2] 投稿公開OK: {post_id}")
    return post_id


def main():
    post = get_today_post()
    if not post:
        print("本日の投稿スケジュールなし。スキップします。")
        return

    image_filename = post["image"].strip()
    caption        = post["caption"].strip().replace("\\n", "\n")
    image_url = (
        f"https://raw.githubusercontent.com/"
        f"{REPO_OWNER}/{REPO_NAME}/{BRANCH}/posts/images/{image_filename}"
    )

    print(f"投稿開始 [{post['date']}]: {image_filename}")
    print(f"画像URL: {image_url}")

    container_id = create_media_container(image_url, caption)
    wait_until_ready(container_id)
    post_id = publish_media(container_id)
    print(f"投稿完了! post_id={post_id}")


if __name__ == "__main__":
    main()
