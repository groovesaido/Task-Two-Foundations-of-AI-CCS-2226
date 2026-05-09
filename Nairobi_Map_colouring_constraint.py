#STEPHEN MUIGA KIRAGU
#CIT-223-054/2024

#adjacency list for the regions
graph = {
    "Westlands": [
        "Dagoretti North",
        "Starehe",
        "Kasarani"
    ],

    "Dagoretti North": [
        "Westlands",
        "Dagoretti South",
        "Starehe"
    ],

    "Dagoretti South": [
        "Dagoretti North",
        "Langata"
    ],

    "Langata": [
        "Dagoretti South",
        "Kibra"
    ],

    "Kibra": [
        "Langata",
        "Starehe"
    ],

    "Starehe": [
        "Westlands",
        "Dagoretti North",
        "Kibra",
        "Embakasi West",
        "Kamukunji",
        "Makadara"
    ],

    "Kamukunji": [
        "Starehe",
        "Makadara",
        "Embakasi Central"
    ],

    "Makadara": [
        "Starehe",
        "Kamukunji",
        "Embakasi Central"
    ],

    "Embakasi Central": [
        "Kamukunji",
        "Makadara",
        "Embakasi East",
        "Embakasi South"
    ],

    "Embakasi East": [
        "Embakasi Central",
        "Embakasi South",
        "Embakasi North"
    ],

    "Embakasi South": [
        "Embakasi Central",
        "Embakasi East",
        "Embakasi West"
    ],

    "Embakasi West": [
        "Embakasi South",
        "Starehe",
        "Roysambu"
    ],

    "Roysambu": [
        "Embakasi West",
        "Kasarani"
    ],

    "Kasarani": [
        "Westlands",
        "Roysambu",
        "Ruaraka"
    ],

    "Ruaraka": [
        "Kasarani",
        "Mathare"
    ],

    "Mathare": [
        "Ruaraka",
        "Eastleigh"
    ],

    "Eastleigh": [
        "Mathare",
        "Kamukunji"
    ]
}
#colors to be assigned
colours=["Red","Green","Blue"]

# dictionary for storing the assigned regions
solution={}

# Checking if color assignment is valid
def is_valid(region, color):
    for neighbor in graph[region]:
        if neighbor in solution and solution[neighbor] == color:
            return False
    return True

# Backtracking algorithm
def solve(regions):
    # If all regions are colored
    if len(solution) == len(graph):
        return True

    # Select next uncolored region
    region = regions[0]

    # Try each color
    for color in colours:
        if is_valid(region, color):
            solution[region] = color

            # Recursive call
            if solve(regions[1:]):
                return True

            # Backtrack
            del solution[region]

    return False
# Run the solver
regions = list(graph.keys())

if solve(regions):
    print("Solution Found:\n")
    for region, color in solution.items():
        print(region, "->", color)
else:
    print("No solution exists")