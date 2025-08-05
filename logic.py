from config import RAWG_API_KEY, RAWG_API_URL
import requests


API_KEY = RAWG_API_KEY
API_URL = RAWG_API_URL

def fetch_game_reviews(game_name):
    params = {
        "search": game_name,
        "key": API_KEY
    }

    response = requests.get(API_URL, params=params)

    data = response.json()

    if data.get("results"):
        game = data["results"][0]
        name = game["name"]
        rating = game.get("rating", "No rating available")

        ratings = game.get("ratings", [])
        rating_categories = []
        for category in ratings:
            category_name = category.get("title", "Unknown")
            category_percentage = category.get("percent", "0")
            rating_categories.append(f"{category_name}: {category_percentage}%")
        
        output = f"Game: {name}\nAverage Rating: {rating}/5\n"

        if rating_categories:
            output += "\nRating Breakdown:\n" + "\n".join(rating_categories)
        else:
            output += "\nNo specific rating categories available."
        
        return output
    
    else:
        return "No results found for the game."
    

    
    

    