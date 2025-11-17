#!./.venv/bin/python
import os
import sys
import time
from misskey import Misskey



misskey = Misskey(
    misskey_api_base_url,
    i = misskey_access_token
)

# 引数から画像を含むディレクトリのパスを取得する
image_dir_path = sys.argv[1]

# 画像をアップロードする
misskey_media_ids = []
for filename in sorted(os.listdir(image_dir_path)):
    if filename.endswith('.png') or filename.endswith('.jpg'):
        file_path = os.path.join(image_dir_path, filename)
        with open(file_path, "rb") as f:
            media = misskey.drive_files_create(f)
            media_id = media['id']
            print(f"アップロードされたファイル: {file_path}, メディアID: {media_id}")
            misskey_media_ids.append(media_id)

#print(f"{misskey_media_ids}")

# 画像のアップロード後、すぐにステータスを投稿しようとするとステータスコード 422 が返ってくるので10秒待機
time.sleep(10)

# 投稿を作成する
status = 'Hello, Misskey!'
misskey.notes_create(status, file_ids=misskey_media_ids, visibility='public')
