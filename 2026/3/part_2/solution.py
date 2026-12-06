def read_file(file_path):
    forest = []
    with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                row = list(line.strip())
                forest.append(row)

    return forest

def test_input():
    forests = {}
    forest_answers = []

    with open("test.txt", "r", encoding="utf-8") as file:
        problem_num = 0

        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.isdigit():
                forest_answers.append(int(line))
                problem_num += 1
            else:
                forests.setdefault(problem_num, []).append(line)

    for problem, forest in forests.items():
        calculated = determine_squares(forest)
        expected = forest_answers[problem]

        assert calculated == expected, (
            f"Problem {problem + 1}: Expected {expected}, but got {calculated}"
        )

    print("All test cases passed!\n")

def determine_squares(forest):
    tree_sq_count = 0
    tree = "#"
    tree_coords = []

    seen_squares = set()

    for row_index, row in enumerate(forest):
        for col_index, land_type in enumerate(row):
            if land_type == tree:
                tree_coords.append((row_index, col_index))

    tree_coords_set = set(tree_coords)
    for i, first_coord in enumerate(tree_coords):
        for second_coord in tree_coords[i + 1:]:
            diff = tuple(a - b for a, b in zip(first_coord, second_coord))
            clockwise_diff = (-diff[1], diff[0])

            transformed_coord_1 = tuple(a + b for a, b in zip(first_coord, clockwise_diff))
            transformed_coord_2 = tuple(a + b for a, b in zip(second_coord, clockwise_diff))
            
            if transformed_coord_1 in tree_coords_set and transformed_coord_2 in tree_coords_set:
                transformed_pair = frozenset([
                    first_coord,
                    second_coord,
                    transformed_coord_1,
                    transformed_coord_2
                ])
                if transformed_pair not in seen_squares:
                    seen_squares.add(transformed_pair)
                    tree_sq_count += 1

    return tree_sq_count

def main():
    print(test_input())
    print(determine_squares(read_file("input.txt")))

def main1():
    forest = []
    with open("single_test.txt", "r", encoding="utf-8") as file:
        for line in file:
            row = list(line.strip())
            forest.append(row)

    for row in forest:
        print(row)

    tree_sq_count = 0
    tree = "#"
    tree_coords = []
    seen_squares = set()

    for row_index, row in enumerate(forest):
        for col_index, land_type in enumerate(row):
            if land_type == tree:
                tree_coords.append((row_index, col_index))

    for i, first_coord in enumerate(tree_coords):
        for second_coord in tree_coords[i + 1:]:
            diff = tuple(a - b for a, b in zip(first_coord, second_coord))
            clockwise_diff = (-diff[1], diff[0])

            transformed_coord_1 = tuple(a + b for a, b in zip(first_coord, clockwise_diff))
            transformed_coord_2 = tuple(a + b for a, b in zip(second_coord, clockwise_diff))
            
            if transformed_coord_1 in tree_coords and transformed_coord_2 in tree_coords:
                transformed_pair = frozenset([
                    first_coord,
                    second_coord,
                    transformed_coord_1,
                    transformed_coord_2
                ])
                if transformed_pair not in seen_squares:
                    seen_squares.add(transformed_pair)
                    tree_sq_count += 1

    print(tree_sq_count)



if __name__ == "__main__":
    main()