from collections import Counter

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

def determine_length(instructions):
    # roygbv
    # rvbgyo

    distance_map = {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    distance = 0
    order = "rvbgyo"
    cur = "r"
    instruction_frequency = Counter(instructions)


    for instruction in order:
        if instruction not in instruction_frequency:
            continue
        if instruction == cur:
            distance += 6 * instruction_frequency[instruction]
            instruction_frequency[instruction] -= instruction_frequency[instruction]
            
        else:
            distance += (distance_map[instruction] - distance_map[cur]) % 6
            instruction_frequency[instruction] -= 1

            if instruction_frequency[instruction] > 0:
                distance += 6 * instruction_frequency[instruction]
                instruction_frequency[instruction] -= instruction_frequency[instruction]

        cur = instruction
        
    return distance

def main():
    test_input()
    print(determine_length(read_file("input.txt")[0]))

if __name__ == "__main__":
    main()