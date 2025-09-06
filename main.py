from models.distance_model import GeoDistanceCalculator

def main():
    calculator = GeoDistanceCalculator()

    print("=== GeoDistance – Location Distance Calculator ===\n")
    place1 = input("Enter the first city or city+pincode: ").strip()
    place2 = input("Enter the second city or city+pincode: ").strip()

    try:
        distance = calculator.distance_between_places(place1, place2)
        print(f"\nDistance between '{place1}' and '{place2}': {distance:.2f} km")
    except ValueError as ve:
        print(f"Error: {ve}")
    except ConnectionError as ce:
        print(f"Error: {ce}")

if __name__ == "__main__":
    main()

