#!/usr/bin/env python3
"""
記事作成ツール
タイトルとタグを入力して、自動的に記事ファイルを生成します
"""

import re
import sys
from datetime import datetime
from pathlib import Path


def slugify(title: str) -> str:
    """
    タイトルをスラッグ形式に変換（ハイフン区切り、小文字、英数字のみ）
    """
    # ASCII以外の文字（日本語など）を削除
    slug = "".join(c if ord(c) < 128 else "" for c in title)
    # 小文字に変換
    slug = slug.lower()
    # 空白とアンダースコアをハイフンに
    slug = re.sub(r"[\s_]+", "-", slug)
    # 英数字とハイフン以外を除去
    slug = re.sub(r"[^a-z0-9\-]", "", slug)
    # 連続ハイフンを1つに
    slug = re.sub(r"-+", "-", slug)
    # 両端ハイフンを除去
    slug = slug.strip("-")
    return slug if slug else "untitled"


def create_post(title: str, tags: list[str]) -> str:
    """
    記事ファイルを作成し、ファイル名を返す
    """
    today = datetime.now().strftime("%Y-%m-%d")
    slug = slugify(title)
    filename = f"{today}-{slug}.md"
    filepath = Path(__file__).parent / "_posts" / filename

    # テンプレート生成
    tags_str = ",".join(tags)
    template = f"""---
layout: post
title:  {title}
tags:   [{tags_str}]
image:
---

### 文脈


### 方針


### 使用例

"""

    # ファイル作成
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(template)

    return str(filepath)


def main():
    print("記事作成ツール")
    print("=" * 40)

    # コマンドライン引数またはインタラクティブ入力
    if len(sys.argv) > 1:
        # コマンドライン引数から入力
        title = sys.argv[1]
        tags = sys.argv[2:] if len(sys.argv) > 2 else []
    else:
        # インタラクティブ入力
        title = input("記事タイトルを入力してください: ").strip()
        if not title:
            print("エラー: タイトルが空です")
            sys.exit(1)

        # タグ入力
        tags_input = input("タグを入力してください（カンマ区切り）: ").strip()
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    if not tags:
        print("警告: タグが指定されていません")

    # ファイル作成
    try:
        filepath = create_post(title, tags)
        print("\n✓ 記事を作成しました")
        print(f"  ファイルパス: {filepath}")
        print(f"  今日の日付: {datetime.now().strftime('%Y-%m-%d')}")
    except Exception as e:
        print(f"エラー: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
