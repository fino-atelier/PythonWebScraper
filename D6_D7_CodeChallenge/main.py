# BLUEPRINT | DONT EDIT

import requests

movie_ids = [
    238, 680, 550, 185, 641, 515042, 152532, 120467, 872585, 906126, 840430
]

# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:
for movie_id in movie_ids:
    url = f"https://nomad-movies-2.nomadcoders.workers.dev/movies/{movie_id}"
    response = requests.get(url)
    data = response.json()
    title = data["title"]
    overview = data["overview"]
    vote_average = data["vote_average"]
    print(f"Title: {title} | Overview: {overview} | Vote_Average: {vote_average}")

# /YOUR CODE