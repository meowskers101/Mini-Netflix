MOVIES = [
                        {
                            "title": "Kpop Demon Hunters",
                            "year": 2025,
                            "genre": "animation, musical, action",
                            "summary": "An animated musical-action adventure where a grieving detective and a band of performers battle supernatural forces.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Kpop+Demon+Hunters+2025",
                            "url": "https://youtu.be/3JTVQTk36R8"
                        },
                        {
                            "title": "Cars",
                            "year": 2006,
                            "genre": "animation, sports, comedy, family",
                            "summary": "Hotshot rookie racer Lightning McQueen gets stranded in the forgotten town of Radiator Springs on his way to the Piston Cup Championship.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Cars+2006",
                            "url": "https://www.youtube.com/watch?v=W_H7_tDHFE8"
                        },
                        {
                            "title": "Finding Nemo",
                            "year": 2003,
                            "genre": "animation, adventure, family, drama",
                            "summary": "An overly cautious clownfish, Marlin, must overcome his fears and travel across the ocean to rescue his son, Nemo.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Finding+Nemo+2003",
                            "url": "https://www.youtube.com/watch?v=9oQ628Seb9w"
                        },
                        {
                            "title": "Spirited Away",
                            "year": 2001,
                            "genre": "animation, fantasy, adventure",
                            "summary": "A young girl enters a mysterious spirit world and must find a way to save her parents and return home.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Spirited+Away+2001",
                            "url": "https://www.youtube.com/watch?v=ByXuk9QqQkk"
                        },
                        {
                            "title": "The Incredibles",
                            "year": 2004,
                            "genre": "animation, action, family",
                            "summary": "A family of undercover superheroes, trying to live a quiet suburban life, are forced into action to save the world.",
                            "poster": "https://via.placeholder.com/300x450.png?text=The+Incredibles+2004",
                            "url": "https://www.youtube.com/watch?v=eZbzbC9285I"
                        },
                        {
                            "title": "Wall-E",
                            "year": 2008,
                            "genre": "animation, sci-fi, romance, family",
                            "summary": "A small waste-collecting robot inadvertently embarks on a space journey that will decide the fate of mankind.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Wall-E+2008",
                            "url": "https://www.youtube.com/watch?v=ZisWjdjs-gM"
                        },
                        {
                            "title": "How to Train Your Dragon",
                            "year": 2010,
                            "genre": "animation, adventure, family",
                            "summary": "A young Viking befriends a dragon, challenging his tribe's traditions and changing the world for both humans and dragons.",
                            "poster": "https://via.placeholder.com/300x450.png?text=How+to+Train+Your+Dragon+2010",
                            "url": "https://www.youtube.com/watch?v=Gf8uV4G1nNo"
                        },
                        {
                            "title": "Zootopia",
                            "year": 2016,
                            "genre": "animation, comedy, family, crime",
                            "summary": "In a city of anthropomorphic mammals, a rookie bunny cop and a cynical con artist fox must work together to uncover a conspiracy.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Zootopia+2016",
                            "url": "https://www.youtube.com/watch?v=jWM0ct-OLsM"
                        },
                        {
                            "title": "Coco",
                            "year": 2017,
                            "genre": "animation, family, musical, fantasy",
                            "summary": "A young boy dreams of becoming a musician and enters the Land of the Dead to learn his family's history.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Coco+2017",
                            "url": "https://www.youtube.com/watch?v=Rvr68u6k5sI"
                        },
                        {
                            "title": "Spider-Man: Into the Spider-Verse",
                            "year": 2018,
                            "genre": "animation, action, adventure, sci-fi",
                            "summary": "Teen Miles Morales becomes Spider-Man and joins other Spider-People from alternate universes to stop a threat to all realities.",
                            "poster": "https://via.placeholder.com/300x450.png?text=Spider-Man%3A+Into+the+Spider-Verse+2018",
                            "url": "https://www.youtube.com/watch?v=vM6R8WnLa4E"
                        }
                    ]

import streamlit as st
import os
import json


st.set_page_config(page_title='Mini Netflix', layout='wide')
st.title('Mini Netflix')
genre_filters = ["drama", "comedy","action","horror","sci-fi","romance","thriller","fantasy","sports","musical","family","adventure","animation"]
st.sidebar.header("Search & Filters")
query = st.sidebar.text_input("Search title or year", "")
year_filter = st.sidebar.slider("Year range", 2000, 2025, (2000,2025))

selected_genres = st.sidebar.multiselect("Genres", genre_filters)
def search_movies(query, year_range, selected_genres=None):
                        query_lower = query.lower()
                        start_year, end_year = year_range
                    
                        return [
                            movie
                            for movie in MOVIES
                            if query_lower in movie['title'].lower()
                            and start_year <= movie['year'] <= end_year
                            and (
                                not selected_genres
                                or any(g.lower() in movie.get('genre', '').lower() for g in selected_genres)
                            )
                        ]
                    
filtered = search_movies(query or "", year_filter, selected_genres=selected_genres)
# ratings storage (simple JSON next to this file)
RATINGS_FILE = os.path.join(os.path.dirname(__file__), "ratings.json")
try:
    with open(RATINGS_FILE, "r", encoding="utf-8") as _f:
        ratings = json.load(_f)
except Exception:
    ratings = {}
                    
for movie in filtered:
                        # Use the movie poster if provided; otherwise fall back to the placeholder
                        poster_val = (movie.get("poster") or "").strip()
                        poster_to_show = poster_val if poster_val else PLACEHOLDER_POSTER
                        st.image(poster_to_show, use_container_width=True)
                        st.subheader(f"{movie['title']} ({movie['year']})")
                        st.caption(movie["summary"])
                    
                        # Trailer button (always present)
                        if st.button(f"▶️ Play Trailer: {movie['title']}", key=movie['title'] + "_trailer"):
                            st.video(movie["url"])
                    
                        # Full movie button (only if a free/full YouTube URL is provided)
                        if movie.get("full_url"):
                            if st.button(f"▶️ Watch Full Movie: {movie['title']}", key=movie['title'] + "_full"):
                                st.video(movie["full_url"])
                        else:
                            query = movie['title'].replace(' ', '+') + "+full+movie"
                            yt_search = f"https://www.youtube.com/results?search_query={query}"
                            st.markdown(f"[Search YouTube for full movie (may not be free/official)]({yt_search})")
                        # Ratings UI (minimal)
                        title_key = movie['title']
                        existing = ratings.get(title_key, [])
                        if existing:
                            avg = sum(existing) / len(existing)
                            st.write(f"Average rating: {avg:.2f} ⭐ ({len(existing)} votes)")
                        else:
                            st.write("No ratings yet")

                        user_rating = st.selectbox("Your rating", [1, 2, 3, 4, 5], index=2, key=title_key + "_sel")
                        if st.button("Rate", key=title_key + "_rate"):
                            existing.append(int(user_rating))
                            ratings[title_key] = existing
                            try:
                                with open(RATINGS_FILE, "w", encoding="utf-8") as f:
                                    json.dump(ratings, f, indent=2, ensure_ascii=False)
                                st.success(f"Recorded rating {user_rating} for {title_key}")
                            except Exception as e:
                                st.error(f"Could not save rating: {e}")
                                
                                st.success(f"Recorded rating {user_rating} for {title_key}")
                            except Exception as e:
                                st.error(f"Could not save rating: {e}")

