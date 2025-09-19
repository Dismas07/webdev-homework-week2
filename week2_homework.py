# week 2 practicum
# Combine GET from IMDb API and POST to JSONPlaceholder (3 movies)

import requests

# --- Step 1: GET movies from IMDb ---
print("=== GET Request to IMDb API ===")
url_get = "https://api.imdbapi.dev/titles?types=MOVIE&year=2025"
response_get = requests.get(url_get)

if response_get.status_code == 200:
    data = response_get.json()
    titles = data.get("titles", [])

    if titles:
        # Ambil 3 movie pertama
        first_three = titles[:3]

        # --- Step 2: Loop dan POST ke JSONPlaceholder ---
        print("\n=== POST Requests to JSONPlaceholder ===")
        url_post = "https://jsonplaceholder.typicode.com/posts"

        for idx, movie in enumerate(first_three, start=1):
            movie_title = movie.get("primaryTitle")
            movie_year = movie.get("startYear")

            payload = {
                "title": movie_title,
                "body": f"Released in {movie_year}",
                "userId": 1
            }

            response_post = requests.post(url_post, json=payload)

            print(f"\nPOST {idx}: {movie_title} ({movie_year})")
            print("Status Code:", response_post.status_code)
            print("Response Body:", response_post.json())
    else:
        print("No movies found.")
        exit()
else:
    print("Error:", response_get.status_code, response_get.text)
    exit()
