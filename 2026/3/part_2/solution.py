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
    cur_row_trees = []


    for row_index, row in enumerate(forest):
        for col_index, land_type in enumerate(row):
            if land_type == tree:
                cur_row_trees.append(col_index)

        for i, col_index in enumerate(cur_row_trees):
            for second_col_index in cur_row_trees[i + 1:]:
                len_sq_side = second_col_index - col_index
                # This essentially ensures we don't count the bottom row of the square
                # which would double count the square
                if row_index + len_sq_side >= len(forest):
                    continue
                if forest[row_index + len_sq_side][col_index] == tree and forest[row_index + len_sq_side][col_index + len_sq_side] == tree:
                    tree_sq_count += 1

        cur_row_trees = []

    return tree_sq_count

def main1():
    print(test_input())
    print(determine_squares(read_file("input.txt")))

def main():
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


    for row_index, row in enumerate(forest):
        for col_index, land_type in enumerate(row):
            if land_type == tree:
                print("Current Coordinate of tree: (", row_index, ",", col_index, ")")

                # cur_row_trees.append(col_index)

        # print("This is cur_row_trees", cur_row_trees)

        for i, col_index in enumerate(cur_row_trees):
            # for second_col_index in cur_row_trees[i + 1:]:
                len_sq_side = second_col_index - col_index
                print("First Coordinate: (", row_index, ",", col_index, ")")
                print("Second Coordinate: (", row_index, ",", second_col_index, ")")
                print("Third Coordinate: (", row_index + len_sq_side, ",", col_index, ")")
                print("Fourth Coordinate: (", row_index + len_sq_side, ",", col_index + len_sq_side, ")")
                print("\n")
                print("ORRRRR")
                print("\n")
                print("First Coordinate: (", row_index, ",", col_index, ")")
                print("Second Coordinate: (", row_index, ",", second_col_index, ")")
                print("Third Coordinate: (", row_index + len_sq_side, ",", col_index, ")")
                print("Fourth Coordinate: (", row_index + len_sq_side, ",", col_index + len_sq_side, ")")
                print("\n")
                # This essentially ensures we don't count the bottom row of the square
                # which would double count the square
                if row_index + len_sq_side >= len(forest):
                    continue
                if forest[row_index + len_sq_side][col_index] == tree and forest[row_index + len_sq_side][col_index + len_sq_side] == tree:
                    tree_sq_count += 1
                if forest[row_index + len_sq_side][col_index] == tree and forest[row_index + len_sq_side][col_index + len_sq_side] == tree:
                    tree_sq_count += 1

        cur_row_trees = []

    print(tree_sq_count)



if __name__ == "__main__":
    main()