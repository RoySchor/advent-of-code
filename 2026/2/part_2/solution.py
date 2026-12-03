
def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().splitlines()

def test_input():
    data = read_file("test.txt")
    input_to_solution = {}
    i = 0
    while i < len(data):
        input_to_solution[data[i]] = int(data[i + 1])
        i += 2

    for key, value in input_to_solution.items():
        calculated_distance = determine_length(key)
        assert calculated_distance == value, f"Expected {value} for input '{key}', but got {calculated_distance}"

    print("All test cases passed!\n")

def determine_length(input):
    # roygbv
    # rvbgyo
    order = {
        "r": 0,
        "v": 1,
        "b": 2,
        "g": 3,
        "y": 4,
        "o": 5
    }
    sorted_input = sorted(
        input,
        key=lambda x: order[x]
    )

    distance_map = {
        "r": {
            "r": 6,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
        },
        "o": {
            "o": 6,
            "y": 1,
            "g": 2,
            "b": 3,
            "v": 4,
            "r": 5
        },
        "y": {
            "y": 6,
            "g": 1,
            "b": 2,
            "v": 3,
            "r": 4,
            "o": 5
        },
        "g": {
            "g": 6,
            "b": 1,
            "v": 2,
            "r": 3,
            "o": 4,
            "y": 5
        },
        "b": {
            "b": 6,
            "v": 1,
            "r": 2,
            "o": 3,
            "y": 4,
            "g": 5
        },
        "v": {
            "v": 6,
            "r": 1,
            "o": 2,
            "y": 3,
            "g": 4,
            "b": 5
        }
    }

    cur = "r"
    distance = 0
    for instruction in sorted_input:
        distance += distance_map[cur][instruction]
        cur = instruction

    return distance

def main():
    test_input()
    print(determine_length(read_file("input.txt")[0]))



if __name__ == "__main__":
    main()