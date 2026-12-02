from pathlib import Path


def parse(text):
    return text.strip().splitlines()


def part1(data):
    return None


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
