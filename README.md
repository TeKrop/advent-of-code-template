# 🎅 Advent of Code 20XX
![Made with Python](https://img.shields.io/badge/Python-v3.15-blue?logo=python&logoColor=white)
[![AoC 20XX](https://img.shields.io/badge/20XX-%200-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/20XX)
[![License: MIT](https://img.shields.io/github/license/TeKrop/advent-of-code-20XX)](https://github.com/TeKrop/advent-of-code-20XX/blob/main/LICENSE)

Advent of Code 20XX solutions in Python. It uses `uv` for dependencies management, `typer` for CLI commands, and `pyinstrument` for profiling. My goal is to write the most readable, understandable and maintainable solutions IMO, which are not necessarily the most performant ones.

The project comes with a dotenv file in which you can specify an `AOC_SESSION_ID` if you wish to automate your input retrieval, and make an answer from CLI directly.

## 💽 Install
The project uses `uv` for dependencies management, install it first : https://docs.astral.sh/uv/getting-started/installation/

Then, install dependencies with `uv sync` (it downloads Python 3.15 if needed)

To record timings in the README, also install `hyperfine`: https://github.com/sharkdp/hyperfine#installation

## 🏃 Run

Global usage
```
Usage: aoc.py [OPTIONS] COMMAND [ARGS]...

╭─ Options ────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --install-completion        <bool>  Install completion for the current shell.                                        │
│ --show-completion           <bool>  Show completion for the current shell, to copy it or customize the installation. │
│ --help                      <bool>  Show this message and exit.                                                      │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Commands ───────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ run              Run the solution for a given day.                                                                   │
│ create-next-day  Create the folder structure and files for the next day                                              │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

Run solution for a given day
```
Usage: aoc.py run [OPTIONS] {day}

Run the solution for a given day.

If --benchmark is used, pyinstrument will profile the process.

If --submit is used, solution will be submitted on AoC website using your AOC_SESSION_ID.

╭─ Arguments ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ *    day      <int range> [1<=x<=12]  Day of solution to run (ex: 1 for day01) [required]                                                │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --data-type                      <example|input>  Data type: 'input' for user data, or 'example' for example data [default: input]       │
│ --benchmark    --no-benchmark    <bool>           Activate benchmark mode is specified [default: no-benchmark]                           │
│ --submit       --no-submit       <bool>           Submit the solution on AoC (AOC_SESSION_ID needed) [default: no-submit]                │
│ --help                           <bool>           Show this message and exit.                                                            │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

## 🛠️ Development

The project requires Python 3.15. A `justfile` gives shortcuts to common tasks (`just` lists them):

- `just bench [day]` : time every existing day (or one day) with `hyperfine` on `input.txt` and write the results in the Progress table. Times include interpreter startup
- `just check` : type checking with `pyrefly` (strict preset)
- `just lint` : linting with `ruff`, then cognitive complexity check with `complexipy`
- `just format` : formatting with `ruff`
- `just lock` : upgrade dependencies in the lock file

## 🎯 Progress

| Day    | Part 1 | Part 2 | Time |
|--------|--------|--------|------|
| Day 1  |       |       |  |
| Day 2  |       |       |  |
| Day 3  |       |       |  |
| Day 4  |       |       |  |
| Day 5  |       |       |  |
| Day 6  |       |       |  |
| Day 7  |       |       |  |
| Day 8  |       |       |  |
| Day 9  |       |        |  |
| Day 10 |       |        |  |
| Day 11 |       |        |  |
| Day 12 |        |        |  |

<!-- bench-note -->
<!-- /bench-note -->

*Legend: ⭐ = Star won (solution implemented)*
