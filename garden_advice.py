# Hardcoded values for the season and plant type
# The season and plant type are used in the rest 
# of the code to determine the gardening advice.
season = "summer"  # TODO: Replace with input() to allow user interaction.
plant_type = "flower"  # TODO: Replace with input() to allow user interaction.

# Variable to hold gardening advice. The advice will be 
# built up based on the season and plant type.
# The variable is initialized as an empty string and will 
# be appended with specific advice based on the conditions checked later in the code.
advice = ""

# Determine advice based on the season
# Specific advice is given for summer and winter, 
# while a default message is provided for other seasons.
def get_season_advice(season):
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season.\n"

# Determine advice based on the plant type
# Specific advice is given for flowers and vegetables,
# while a default message is provided for other plant types.
def get_plant_advice(plant_type):
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."
    
advice = get_season_advice(season) + get_plant_advice(plant_type)
# Print the generated advice
print(advice)

# TODO: Examples of possible features to add:
# - Add detailed comments explaining each block of code.
# - Refactor the code into functions for better readability and modularity.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
