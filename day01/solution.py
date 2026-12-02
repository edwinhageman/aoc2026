import math
from collections import Counter
from pathlib import Path


def parse(text):
    return text.strip().splitlines()


def part1(data):
    top_counts = Counter(data).most_common(3)
    return math.prod(int(k) for k, v in top_counts)


def part2(data):
    bottom_counts = sorted(Counter(data).items(), key=lambda x: x[1])[:3]
    return math.prod(int(k) for k, v in bottom_counts)


def main():
    here = Path(__file__).parent
    for name in ["example.txt", "input.txt"]:
        file = here / name
        if file.exists():
            data = parse(file.read_text())
            print(f"{name}: part1={part1(data)}, part2={part2(data)}")


if __name__ == "__main__":
    main()
