recipes = [
    {
        "name": "Veg Fried Rice",
        "ingredients": ["rice", "carrot", "peas", "soy sauce", "onion", "egg"],
        "time_minutes": 20,
        "instructions": "Cook rice and let it cool. Saute onion, carrot, and peas. "
                         "Push to the side, scramble egg. Add rice and soy sauce, mix well."
    },
    {
        "name": "Tomato Pasta",
        "ingredients": ["pasta", "tomato", "garlic", "olive oil", "basil", "salt"],
        "time_minutes": 25,
        "instructions": "Boil pasta. Saute garlic in olive oil, add chopped tomato and cook "
                         "until soft. Mix in pasta, salt, and basil."
    },
    {
        "name": "Vegetable Omelette",
        "ingredients": ["egg", "onion", "tomato", "capsicum", "salt", "pepper"],
        "time_minutes": 10,
        "instructions": "Beat eggs with salt and pepper. Add chopped onion, tomato, and "
                         "capsicum. Pour onto a hot pan and cook both sides."
    },
    {
        "name": "Peanut Butter Toast",
        "ingredients": ["bread", "peanut butter", "banana"],
        "time_minutes": 5,
        "instructions": "Toast the bread. Spread peanut butter and top with sliced banana."
    },
    {
        "name": "Chickpea Salad",
        "ingredients": ["chickpeas", "onion", "tomato", "lemon", "salt", "olive oil"],
        "time_minutes": 10,
        "instructions": "Mix chickpeas, chopped onion, and tomato. Add lemon juice, "
                         "olive oil, and salt. Toss well."
    },
]


def show_all_recipes():
    # Print the name of every recipe with a number
    print("\nAll recipes:")
    for i in range(len(recipes)):
        print(str(i + 1) + ". " + recipes[i]["name"] + " (" + str(recipes[i]["time_minutes"]) + " min)")
    print()


def show_recipe_details(recipe):
    # Print full details of a single recipe.
    print("\n" + recipe["name"])
    print("Time: " + str(recipe["time_minutes"]) + " minutes")
    print("Ingredients: " + ", ".join(recipe["ingredients"]))
    print("Instructions: " + recipe["instructions"])
    print()


def search_by_name():
    # Search recipes whose name contains the given text.
    keyword = input("Enter a recipe name (or part of it): ").strip().lower()
    if keyword == "":
        print("Please type something to search.\n")
        return

    found = []
    for recipe in recipes:
        if keyword in recipe["name"].lower():
            found.append(recipe)

    if not found:
        print("No recipes matched '" + keyword + "'.\n")
        return

    for recipe in found:
        show_recipe_details(recipe)


def search_by_ingredient():
    # Search recipes that contain a given ingredient.
    keyword = input("Enter an ingredient you have: ").strip().lower()
    if keyword == "":
        print("Please type an ingredient to search.\n")
        return

    found = []
    for recipe in recipes:
        for ingredient in recipe["ingredients"]:
            if keyword in ingredient.lower():
                found.append(recipe)
                break  # avoid adding the same recipe twice

    if not found:
        print("No recipes found using '" + keyword + "'.\n")
        return

    print("\nRecipes using '" + keyword + "':")
    for recipe in found:
        show_recipe_details(recipe)


def search_by_multiple_ingredients():
    # Find recipes that can be made using only the ingredients the user has.
    raw_input_text = input("Enter the ingredients you have, separated by commas: ").strip().lower()
    if raw_input_text == "":
        print("Please enter at least one ingredient.\n")
        return

    # Turn "rice, egg, onion" into ["rice", "egg", "onion"]
    have = []
    for item in raw_input_text.split(","):
        cleaned = item.strip()
        if cleaned != "":
            have.append(cleaned)

    print("\nRecipes you can fully make:")
    match_found = False
    for recipe in recipes:
        can_make = True
        for ingredient in recipe["ingredients"]:
            if ingredient.lower() not in have:
                can_make = False
                break
        if can_make:
            print("- " + recipe["name"])
            match_found = True

    if not match_found:
        print("No recipes can be made with only those ingredients.")
    print()


def main_menu():
    while True:
        print("===== Recipe Finder =====")
        print("1. Show all recipes")
        print("2. Search by recipe name")
        print("3. Search by one ingredient")
        print("4. Find recipes I can fully make from my ingredients")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_all_recipes()
        elif choice == "2":
            search_by_name()
        elif choice == "3":
            search_by_ingredient()
        elif choice == "4":
            search_by_multiple_ingredients()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


main_menu()