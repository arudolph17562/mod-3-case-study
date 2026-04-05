



class Vehicle:
    def __init__(self, vehicle_type: str):
        self.vehicle_type = vehicle_type


class Automobile(Vehicle):
    def __init__(self, vehicle_type: str, year: int, make: str, model: str, doors: int, roof: str):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

    def __str__(self):
        return (
            f"Vehicle type: {self.vehicle_type}\n"
            f"Year: {self.year}\n"
            f"Make: {self.make}\n"
            f"Model: {self.model}\n"
            f"Number of doors: {self.doors}\n"
            f"Type of roof: {self.roof}"
        )


def get_year(prompt="Enter the year: "):
    while True:
        val = input(prompt).strip()
        if not val:
            print("Year cannot be empty. Please enter a valid year.")
            continue
        try:
            year = int(val)
            if year < 1886:  # first gasoline automobile year as a sanity check
                print("Please enter a realistic year (1886 or later).")
                continue
            return year
        except ValueError:
            print("Invalid input. Please enter a numeric year.")


def get_doors(prompt="Enter the number of doors (2 or 4): "):
    while True:
        val = input(prompt).strip()
        if val in ("2", "4"):
            return int(val)
        print("Invalid input. Please enter 2 or 4.")


def get_roof(prompt="Enter the type of roof (solid or sun roof): "):
    valid = {"solid": "solid", "sun roof": "sun roof", "sunroof": "sun roof", "sun-roof": "sun roof"}
    while True:
        val = input(prompt).strip().lower()
        if val in valid:
            return valid[val]
        print("Invalid input. Please enter 'solid' or 'sun roof'.")


def main():
    # Vehicle type is always "car" for this app
    vehicle_type = "car"

    print("Please enter the car information.")
    year = get_year()
    make = input("Enter the make: ").strip()
    while not make:
        print("Make cannot be empty.")
        make = input("Enter the make: ").strip()

    model = input("Enter the model: ").strip()
    while not model:
        print("Model cannot be empty.")
        model = input("Enter the model: ").strip()

    doors = get_doors()
    roof = get_roof()

    car = Automobile(vehicle_type, year, make, model, doors, roof)

    print("\nVehicle Information:")
    print(car)


if __name__ == "__main__":
    main()