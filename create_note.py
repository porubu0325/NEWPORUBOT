#!./.venv/bin/python
import random
from misskey import Misskey

with open('./notes.txt', 'r', encoding='utf-8') as f:
	lines = f.readlines()

data = random.choice(lines)

api.notes_create(text=data)
