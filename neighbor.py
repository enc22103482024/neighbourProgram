# Neighbour Program 
# Collects and displays neighbours' name, age, and occupation

def get_neighbour_info():
    
    neighbours = [
        {
            "Name": "Jane",
            "Age": "26",
            "Occupation": "Nurse"
        }
    ]
    return neighbours

def display_neighbours(neighbours):
    print("\n--- Neighbour List ---")
    for i, neighbour in enumerate(neighbours, start=1):
        print(f"Neighbour #{i}:")
        print(f"  Name: {neighbour['Name']}")
        print(f"  Age: {neighbour['Age']}")
        print(f"  Occupation: {neighbour['Occupation']}\n")

# Main program
def main():
    neighbours = get_neighbour_info()
    display_neighbours(neighbours)



    main()
