# Create a program that allows entering information for n video games
# and saves them to a CSV file.
# Must include:
# Name
# Genre
# Developer
# ESRB Rating

import csv
import os

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "video_game.csv")

video_games = []


def ask_quantity():
    while True:
        try:
            quantity = int(input("Enter the number of video games to add: "))
            if quantity > 0:
                return quantity
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


def ask_game_info():
    name = input("Enter the game name: ")
    genre = input("Enter the game genre: ")
    developer = input("Enter the game developer: ")
    rating = input("Enter the ESRB rating\nE-Everyone| E10+ | T-Teen| M-Mature | AO-Adults Only | RP-Rating Pending: ").upper().strip()
    return {
        "Name": name,
        "Genre": genre,
        "Developer": developer,
        "Rating": rating
    }


def create_csv():
    with open(CSV_PATH, "w", newline="") as csvfile:
        fieldnames = ["Name", "Genre", "Developer", "Rating"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for game in video_games:
            writer.writerow(game)
    print("\nVideo game information saved to video_game.csv")


def main():
    quantity = ask_quantity()
    for x in range(quantity):
        print(f"\nEnter information for video game {x + 1}:")
        game = ask_game_info()
        video_games.append(game)
    create_csv()


main()
