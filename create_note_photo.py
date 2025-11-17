#!./.venv/bin/python
import os
import random
import sys
import time
from misskey import Misskey

# 登録した認証情報
image_directory = './photos'

# 引数から画像を含むディレクトリのパスを取得する
print(image_directory + 'より、画像を検索します')

# メディアを選び、画像をアップロード
misskey = Misskey(
    api_baseurl,
    i = api_token
)

misskey_media_ids = []
def post_random_image():
	for filename in sorted(os.listdir(image_directory)):
		images = [f for f in os.listdir(image_directory) if filename.endswith(('jpg', 'jpeg', 'png', 'gif', 'webp'))]
		if images:
			random_image = random.choice(images)
			image_path = os.path.join(image_directory, random_image)
			print('画像を発見しました')
			# 画像をアップロードする
			print(image_path + 'をアップロードします')
			with open (image_path, "rb") as filename:
				media = misskey.drive_files_create(filename)
				media_id = media['id']
				print('以下のメディアIDで投稿を行いました' + media_id) 
				misskey_media_ids.append(media_id)
				# 10秒待機
				time.sleep(10)
				status = 'test'
				misskey.notes_create(status, file_ids=misskey_media_ids, visibility='public')
				exit()	
		else:
			print(image_directory + '内の画像が見つかりませんでした')
			# return None

# 投稿を作成する
# status = 'test'
# misskey.notes_create(status, file_ids=misskey_media_ids, visibility='public')

if __name__ == '__main__':
	post_random_image()
	exit()
#↑これめっちゃ必要
#		file_path = os.path.join(image_directory, filename)
#		with open (file_path, "rb") as filename:
#			media = misskey.drive_files_create(filename)
#			media_id = media['id']

#print(f"{misskey_media_ids}")

# 画像のアップロード後、すぐにステータスを投稿しようとするとステータスコード 422 が返ってくるので10秒待機
# time.sleep(10)



# メディアを選ぶ
# def post_random_image():
# )
#                media = api.media_upload(filename=image_path).media_id_string
#
#                client.create_tweet(media_ids=[media])

# if __name__ == '__main__':
#        post_random_image()
