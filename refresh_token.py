"""
Instagram 長期トークン更新スクリプト
毎月1回 GitHub Actions が自動実行 → Secrets を更新

※ 長期トークンの有効期限は60日。50日おきに更新することで失効を防ぐ。
"""

import os
import requests

ACCESS_TOKEN = os.environ["IG_ACCESS_TOKEN"]


def refresh_long_lived_token(token: str) -> str:
    resp = requests.get(
        "https://graph.facebook.com/v21.0/oauth/access_token",
        params={
            "grant_type": "ig_refresh_token",
            "access_token": token,
        },
    )
    resp.raise_for_status()
    data = resp.json()
    new_token = data["access_token"]
    expires_in = data.get("expires_in", "不明")
    print(f"トークン更新成功。有効期限: {expires_in}秒 後")
    return new_token


def update_github_secret(token: str) -> None:
    """GitHub CLI 経由でSecretsを更新（gh コマンドが必要）"""
    import subprocess

    repo = f"{os.environ['REPO_OWNER']}/{os.environ['REPO_NAME']}"
    result = subprocess.run(
        ["gh", "secret", "set", "IG_ACCESS_TOKEN", "--body", token, "--repo", repo],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"Secret更新失敗: {result.stderr}")
    print("GitHub Secret (IG_ACCESS_TOKEN) を更新しました。")


if __name__ == "__main__":
    new_token = refresh_long_lived_token(ACCESS_TOKEN)
    update_github_secret(new_token)
