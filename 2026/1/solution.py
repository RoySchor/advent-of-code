from collections import Counter

def get_most_frequent(text_file):
    with open(text_file, "r", encoding="utf-8") as file:
        data = file.read().splitlines()
        data = Counter(data).most_common(3)
        print(data)

        print(int(data[0][0]) * int(data[1][0]) * int(data[2][0]))

def get_least_frequent(text_file):
    with open(text_file, "r", encoding="utf-8") as file:
        data = file.read().splitlines()
        data = Counter(data).most_common()[-3:]

        print(int(data[0][0]) * int(data[1][0]) * int(data[2][0]))


def main():
    print("Most Frequent:")
    get_most_frequent("input.txt")
    print("Least Frequent:")
    get_least_frequent("input.txt")

if __name__ == "__main__":
    main()