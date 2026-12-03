# AdventOfCode
My repository for the amazing [Advent of Code](https://adventofcode.com/) Calendar solutions in Python. It only contains the days & parts that I could finish.

Each year has its own folder. Inside it, each day has its own folder with a `main.py`, a `part1.py`, a `part2.py` and my puzzle input.

## Events

| Year | Event | Solutions |
|------|-------|-----------|
| 2024 | [Advent of Code 2024](https://adventofcode.com/2024) | [2024/](2024/) |
| 2025 | [Advent of Code 2025](https://adventofcode.com/2025) | [2025/](2025/) |
| 2026 | [Advent of Code 2026](https://adventofcode.com/2026) | [2026/](2026/) |

## How To Run

You need [Python 3](https://www.python.org/downloads/) and git installed.

### 1. Get the code

```
git clone https://github.com/sakib1486/AdventOfCode.git
cd AdventOfCode
```

### 2. Create the virtual environment and install the requirements

One virtual environment at the root of the repository covers every year.

**Windows (PowerShell)**

```
python -m venv aoc
.\aoc\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS and Linux**

```
python3 -m venv aoc
source aoc/bin/activate
pip install -r requirements.txt
```

Your prompt should now start with `(aoc)`. Run `deactivate` to leave the virtual environment.

### 3. Run a day

With the virtual environment active, go into the folder of the day you want and run `main.py` from there.

**Windows (PowerShell)**

```
cd "2026\Day 3"
python main.py
```

**macOS and Linux**

```
cd "2026/Day 3"
python main.py
```

It prints the results of part 1 and part 2 for the input given to me. The input is different for every participant, but the code should work the same way.

## Copyright

The solutions in this repository are © 2024-2026 Sakib Hasan.

[Advent of Code](https://adventofcode.com/) and its puzzles are created by and belong to Eric Wastl. This repository is not affiliated with or endorsed by Advent of Code.
