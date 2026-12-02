from itertools import pairwise
from pathlib import Path

WAYPOINTS = {ch: i for i, ch in enumerate('roygbv')}
N = len(WAYPOINTS)


def parse(text):
    return list(text.strip())


def dist(pos, dest):
    return (dest - pos) % N or N


def part1(data):
    program = ['r'] + data
    return sum(dist(WAYPOINTS[p], WAYPOINTS[d]) for p, d in pairwise(program))


def part2(data):
    return None


def main():
    here = Path(__file__).parent
    for name in ["example.txt", "input.txt"]:
        file = here / name
        if file.exists():
            data = parse(file.read_text())
            print(f"{name}: part1={part1(data)}, part2={part2(data)}")


if __name__ == "__main__":
    main()
