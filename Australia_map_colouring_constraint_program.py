#STEPHEN MUIGA KIRAGU
#CIT-223-054/2024

#MAP COLOURING CONSTRAIN PROGRAM

#colors to be assigned
colours=["Red","Green","Blue"]

#adjacency list for the regions
graph={
    "Western Australia":["Northern Territory","South Australia",],
    "Northern Territory":["Western Australia","South Australia","Queensland"],
    "South Australia":["Northern Territory","Western Australia","Queensland","New South Wales"],
    "Queensland":["Northern Territory","New South Wales","South Australia"],
    "New South Wales":["Queensland","South Australia"]
}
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