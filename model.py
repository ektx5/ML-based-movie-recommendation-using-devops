import pandas as pd

data = {
    "user": ["A", "B", "C"],
    "interest": ["fitness", "food", "travel"]
}

df = pd.DataFrame(data)

def recommend(user_input):
    if user_input == "fitness":
        return ["Gym reels", "Workout tips"]
    elif user_input == "food":
        return ["Recipe videos", "Street food reels"]
    else:
        return ["Travel vlogs", "Adventure reels"]
    