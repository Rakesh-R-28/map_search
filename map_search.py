# Location Finder - Mini Google Maps

from geopy.geocoders import Nominatim
import webbrowser


def find_location():
    # Step 1: Create geolocator object
    geolocator = Nominatim(user_agent="location_finder_app")

    # Step 2: Take user input
    place = input("Enter place name: ")

    try:
        # Step 3: Get location details
        location = geolocator.geocode(place)

        # Step 4: Check if location found
        if location:
            print("\n📍 Location Found!")
            print("Address:", location.address)
            print("Latitude:", location.latitude)
            print("Longitude:", location.longitude)

            # Step 5: Open in Google Maps
            url = f"https://www.google.com/maps?q={location.latitude},{location.longitude}"
            webbrowser.open(url)

        else:
            print("❌ Location not found. Try another place.")

    except Exception as e:
        print("⚠️ Error occurred:", e)


def menu():
    while True:
        print("\n===== Location Finder =====")
        print("1. Search Location")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            find_location()
        elif choice == "2":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice. Try again.")


# Run the program
menu()
