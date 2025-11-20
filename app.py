import json
import os

FILE = "bookings.json"

movies = ["Avengers", "Interstellar", "Jawan", "Animal", "Dunki"]

def load_bookings():
    if not os.path.exists(FILE):
        return {m: [] for m in movies}
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
    except:
        return {m: [] for m in movies}
    for m in movies:
        if m not in data:
            data[m] = []
    return data

def save_bookings(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

bookings = load_bookings()

def show_seat_map(movie):
    print(f"\nSeat Map for {movie} (X = booked, O = available):\n")
    for i in range(1, 21):
        mark = "X" if i in bookings[movie] else "O"
        print(f"{i:02d}:{mark}", end="   ")
        if i % 5 == 0:
            print()
    print()

def main():
    print("Basic ticket booking system file")

if __name__ == "__main__":
    main()
