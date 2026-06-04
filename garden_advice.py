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
if season == "summer":
    advice += "Water your plants regularly and provide some shade.\n"
elif season == "winter":
    advice += "Protect your plants from frost with covers.\n"
else:
    advice += "No advice for this season.\n"

# Determine advice based on the plant type
# Specific advice is given for flowers and vegetables,
# while a default message is provided for other plant types.
if plant_type == "flower":
    advice += "Use fertiliser to encourage blooms."
elif plant_type == "vegetable":
    advice += "Keep an eye out for pests!"
else:
    advice += "No advice for this type of plant."

# Print the generated advice
print(advice)

# TODO: Examples of possible features to add:
# - Add detailed comments explaining each block of code.
# - Refactor the code into functions for better readability and modularity.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
