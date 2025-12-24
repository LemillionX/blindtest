import os
import json
import numpy as np

PATH = r"./static/songs"
LIMIT_PER_ANIME = 1

song_list = {"songs": []}
anime_list = [d for d in os.listdir(PATH) if os.path.isdir(os.path.join(PATH, d))]

for anime in anime_list:
    anime_dir = os.path.join(PATH, anime)
    song_files = [
        os.path.join(anime_dir, f)
        for f in os.listdir(anime_dir)
        if os.path.isfile(os.path.join(anime_dir, f))
    ]
    if len(song_files) > LIMIT_PER_ANIME:
        song_files = np.random.choice(song_files, LIMIT_PER_ANIME, replace=False)
    for song in song_files:
        song_list["songs"].append(
            {"src": "." + song.replace("\\", "/"), "answer": anime.split("_")}
        )

print(f"There are {len(anime_list)} anime !")
np.savetxt(
    "anime_list.txt",
    np.char.replace(anime_list, "_", " / "),
    delimiter="\n",
    fmt="%s",
    encoding="utf8",
)

print(f"{len(song_list['songs'])} songs found !")
with open(r"./static/songs/songs.json", "w", encoding="utf8") as output:
    json.dump(song_list, output, indent=4, ensure_ascii=False)
