import requests
import os
import json

class MovieRecommender:
    """
    Class to handle movie recommendations based on user preferences.
    Uses The Movie Database (TMDB) API.
    """

    # TMDB Base URL
    BASE_URL = "https://api.themoviedb.org/3"

    # Mapping from Frontend "Genre" names (Q1_design.html) to TMDB Genre IDs
    GENRE_MAPPING = {
        "Action": 28,
        "Comedy": 35,
        "Drama": 18,
        "Romance": 10749,
        "Horror": 27
    }

    def __init__(self, api_key=None):
        """
        Initialize with an API Key.
        If not provided, tries to get it from environment variable 'TMDB_API_KEY'.
        """
        self.api_key = api_key or os.environ.get("TMDB_API_KEY")
        if not self.api_key:
            print("Warning: No API Key provided. Calls to TMDB will fail.")

    def get_date_range(self, period_choice):
        """
        Converts the user's period choice (from Q2_design.html) to a start and end date.
        """
        if not period_choice:
            return None, None

        period_choice = period_choice.strip()

        if period_choice == "Before 1990":
            return None, "1989-12-31"
        elif period_choice == "1990 - 2000":
            return "1990-01-01", "2000-12-31"
        elif period_choice == "2000 - 2010":
            return "2000-01-01", "2010-12-31"
        elif period_choice == "2010 - 2020":
            return "2010-01-01", "2020-12-31"
        elif period_choice == "After 2020":
            return "2021-01-01", None
        else:
            # Default fallback
            return None, None

    def get_actor_id(self, actor_name):
        """
        Searches for an actor by name and returns their TMDB ID.
        Returns None if not found or if API call fails.
        """
        if not self.api_key or not actor_name:
            return None

        params = {
            "api_key": self.api_key,
            "query": actor_name,
            "language": "en-US",
            "page": 1,
            "include_adult": "false"
        }

        try:
            response = requests.get(f"{self.BASE_URL}/search/person", params=params)
            response.raise_for_status()
            data = response.json()
            results = data.get("results", [])

            if results:
                # Return the ID of the first (most relevant) result
                return results[0].get("id")
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error searching for actor '{actor_name}': {e}")
            return None

    def fetch_recommendation(self, user_preferences):
        """
        Fetches a movie recommendation based on user preferences.

        :param user_preferences: Dictionary containing 'genre', 'period', and optional 'actor'.
        :return: Dictionary with movie details or None if failed.
        """
        if not self.api_key:
            return {"error": "API Key missing. Please set TMDB_API_KEY."}

        genre_name = user_preferences.get('genre')
        period_name = user_preferences.get('period')
        actor_name = user_preferences.get('actor')

        # 1. Prepare Parameters
        params = {
            "api_key": self.api_key,
            "language": "en-US", # Or "fr-FR" if the user wants French
            "sort_by": "popularity.desc",
            "include_adult": "false",
            "include_video": "false",
            "page": 1
        }

        # Add Genre Filter
        if genre_name in self.GENRE_MAPPING:
            params["with_genres"] = self.GENRE_MAPPING[genre_name]

        # Add Date Filter
        start_date, end_date = self.get_date_range(period_name)
        if start_date:
            params["primary_release_date.gte"] = start_date
        if end_date:
            params["primary_release_date.lte"] = end_date

        # Add Actor Filter
        if actor_name:
            actor_id = self.get_actor_id(actor_name)
            if actor_id:
                params["with_cast"] = actor_id
            else:
                print(f"Warning: Actor '{actor_name}' not found, proceeding without actor filter.")

        try:
            # 2. Make Request
            response = requests.get(f"{self.BASE_URL}/discover/movie", params=params)
            response.raise_for_status()

            data = response.json()
            results = data.get("results", [])

            if results:
                # Pick the top result (or random if desired)
                movie = results[0]
                return {
                    "title": movie.get("title"),
                    "overview": movie.get("overview"),
                    "release_date": movie.get("release_date"),
                    "rating": movie.get("vote_average"),
                    "poster_path": f"https://image.tmdb.org/t/p/w500{movie.get('poster_path')}" if movie.get("poster_path") else None
                }
            else:
                return {"message": "No movies found matching criteria."}

        except requests.exceptions.RequestException as e:
            return {"error": f"API Request failed: {str(e)}"}

# Example of how this connects to the "Web Page" choices
def process_user_choices():
    """
    Simulates the retrieval of choices from the web pages.
    In a real web app (Flask/Django), these would be passed via POST request.
    """

    # Simulating input from Q1_design.html and Q2_design.html
    # Imagine this data came from the frontend
    print("--- Simulating User Choices from Web Pages ---")

    # Example 1
    user_input_1 = {
        "genre": "Action",       # From Q1
        "period": "2010 - 2020", # From Q2
        "actor": "Tom Cruise"    # From potential Q3
    }

    print(f"User selected: {user_input_1}")

    # Initialize Recommender (Replace 'YOUR_API_KEY' with a real key)
    # You can get a free key at https://www.themoviedb.org/documentation/api
    recommender = MovieRecommender(api_key="YOUR_TMDB_API_KEY_HERE")

    recommendation = recommender.fetch_recommendation(user_input_1)

    print("\nResult:")
    print(json.dumps(recommendation, indent=2))

if __name__ == "__main__":
    process_user_choices()
