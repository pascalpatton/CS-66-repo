import json
import random

# Here are correct solutions to Assignment 1 (Do NOT Modify)
# Included for your convenience.
VALID_COMMANDS = ['move', 'fight', 'look', 'inventory', 'exit']

def get_safe_input(raw_input):
    cleaned_input = raw_input.lower().strip()
    if len(cleaned_input) == 0:
        return "BLANK_COMMAND"
    return cleaned_input

def search_command(command_list, cleaned_input):
    for command in command_list:
        if cleaned_input == command:
            return command
    return None

def process_command(command_list, raw_user_input):
    cleaned_input = get_safe_input(raw_user_input)
    if cleaned_input == "BLANK_COMMAND":
        return "ERROR: Command cannot be blank."
    valid_command = search_command(command_list, cleaned_input)
    if valid_command:
        return valid_command
    else:
        return "ERROR: Unknown command."
    



# ASSIGNMENT 2: JSON, Dictionaries, and Random

#In this assignment, you study the provided game_data.json file, and use it to do a few things:

#1. Load the game data (load_game_data) - very similar to in-class exercises.
#2. Generate a character name that may or may not have a prefix and/or a suffix.
#3. Create a hero object, which is a dictionary containing information about a game character - including their name, their inventory, their hit points, etc.


"""
TODO: Implement this function
Loads data from a JSON file.
Look at how this is used in the mock_character_creation function below.
"""
def load_game_data(filename):
    j = open(filename)
    game_json = json.load(j)
    return game_json
    pass


"""
TODO: Implement this function
Generates a name by randomly combining three parts.

The final name must always include a basic Name (see game_data.json).

The prefix and suffix should be included ONLY IF the following condition is met for EACH one:

1. Generate a random real number value between 0 and 1 (or an integer between 0 and 100, if you prefer)
2. If that integer is <75 or the real is less than .75, then apply the prefix (respectively, suffix). Otherwise, don't. 

You must "roll the dice" separately for each one!

Hint: Take a look at the mock_character_creation function below and also the json file. What kind of object is name_parts? That's what gets passed into this function. 
"""
def generate_character_name(name_parts):
    
    roll = random.random()
    roll2 = random.random()
    prefxvalue = ""
    sfxvalue = ""
    namevalue = ""

    indx = int((random.random() * len(name_parts["Names"])))
    namevalue = name_parts["Names"][indx] 
    
    if roll < 0.75:
        indx = int((random.random() * len(name_parts["Suffixes"])))
        sfxvalue = name_parts["Suffixes"][indx]
    else:
        sfxvalue= ""

    if roll2 < 0.75:
        indx = int((random.random() * len(name_parts["Prefixes"])))
        prefxvalue = name_parts["Prefixes"][indx]
    else:
        prefxvalue = ""

    final = namevalue
    
    if prefxvalue != "":
        final = prefxvalue + " " + final
    
    if sfxvalue != "":
        final = final + " " + sfxvalue

    return final
    
    


"""
TODO: Implement this function
Initializes the hero's game state dictionary. A Hero is basically just a dictionary containing hero information, plus a name, and an inventory.

This dictionary should draw a lot of its information from the game_data.json file's base_stats attribute. It will look very similar to that.
Two additional elements, beyond the information in the JSON base_stats attribute, should be included in the hero object: 
1. 'inventory' - an initially empty list.
2. 'name' - supplied as function input.
"""
def create_hero(name, data):
    stats = data["assets"]["base_stats"]
    hero = stats.copy()
    hero["inventory"] = []
    hero["name"] = name
    return hero

    pass


#  This code is given to you - don't modify it.
"""This function creates a hero object - combining everything we've done so far.
Please read it and understand how it works and what it does.
"""
def mock_character_creation(raw_input, data_file):
    game_data = load_game_data(data_file)
    
    # Input check (uses HW1 function!)
    processed_input = get_safe_input(raw_input) 
    
    final_name = ""
    if processed_input == "BLANK_COMMAND":
        name_parts = game_data['assets']['names']
        final_name = generate_character_name(name_parts)
    else:
        # Use the cleaned name provided by the user (capitalized for presentation)
        final_name = processed_input.capitalize() 
    
    # Create hero object
    hero = create_hero(final_name, game_data)
    return hero


#################################
# HERE ARE SOME LOCAL TESTS FOR YOU TO RUN (AND WRITE)
#################################

# NOTE: You must have the 'game_data.json' file in the same directory!
# cd ~/documents/Python_spring26/Homeowork2/
# NOTE: Even more important - you need to RUN your code IN that directory. It's kind of an odd concept, but you will get used to it: 

# If you look way down below in the terminal (click 'terminal', below), you probably see that you're in some folder called "C:\ blah blah blah ... \CS66>", i.e., the folder that you're looking at in the left sidebar. But if your code for this assignment is inside a subfolder, like mine is, even if you can see it as a subfolder in the left sidebar, then you need to be in "C:\ blah blah blah ... \CS66\Homework2>", and if you aren't there then VSCode has no clue what "game_data.json" means.

# You can go into the terminal and type 'cd filepath' where filepath = the full filepath to the folder that your files are in, like "C:\.....\CS66\Homework2".

# 1. Test load_game_data 
#game_data = load_game_data("game_data.json")
#print("\n--- Test 1: Data Loading ---")
#print("Base HP loaded:", game_data['assets']['base_stats']['hp']) 

# 2. Test generate_character_name 
#names_to_use = game_data['assets']['names']
#print("\n--- Test 2: Name Generation ---")
#print("Generated Name:", generate_character_name(names_to_use))

# 4. Test mock_character_creation
#hero_a = mock_character_creation(" GIMLI, SON OF GLOIN ", "game_data.json")
#print("\n--- Test 3: Integration (User Input) ---")
#print("Hero A Name:", hero_a['name'])
#print("Hero A Attack:", hero_a['attack'])"""

# Write more tests yourself! Test thoroughly!
#print(generate_character_name(game_data["assets"]["names"]))
# Comment all of these out when you submit your code.
