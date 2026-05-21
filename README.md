# Tower of Hanoi — ASCII Visualizer

**Linux Foundation LFX Mentorship Coding Challenge**  
*Broadening the RISC-V High Precision Code Base and Reach*  
Author: Yatharth Kumar · [@tijaruS](https://github.com/tijaruS)

Two implementations — same algorithm, two scripted languages:

| File | Language | Dependencies |
|------|----------|--------------|
| `hanoi.py` | Python 3 | stdlib only (`os`, `sys`, `time`) |
| `hanoi.sh` | Bash | shell only (`bash` 4+, `bc`, `seq`) |

---

## What it does

An animated, colour-coded ASCII visualizer for the Tower of Hanoi puzzle.
Disks gravity-stack from the base upward — each frame reflects the true
physical state after every move.

```
  Tower of Hanoi — 5 disks   Move   7

  disk 3  A → C

      │          │         ██      
      │          │        ████     
      │          │       ██████    
      │          │      ████████   
      │          │    ██████████   
  ═════════  ═════════  ═════════
      A          B          C

  Optimal moves for 5 disks = 2^5 − 1 = 31
```

---

## Concepts demonstrated

### Recursion — `hanoi(n, src, dst, aux)`

The core solver is the canonical divide-and-conquer recursive algorithm,
identical in both implementations:

```
hanoi(n):
  if n == 1 → move disk directly          ← BASE CASE  (no recursion)
  hanoi(n-1, src → aux)                   ← RECURSIVE STEP 1
  move disk n (src → dst)                 ← BASE ACTION at this depth
  hanoi(n-1, aux → dst)                   ← RECURSIVE STEP 2
```

Call-tree depth = `n`. Total moves = **2ⁿ − 1** (provably optimal).  
For `n = 5` disks: 31 moves. For `n = 10`: 1 023 moves.

### Iteration — `render()`

Each animation frame is built by two nested loops:

- **Outer loop** — display rows from top of peg down to the base
- **Inner loop** — left peg (A) → middle (B) → right (C)

Disk position uses **gravity-based indexing**: `peg[0]` is always the
bottom disk, `peg[row]` is the disk at height `row`. A disk is drawn at
display row `r` only when `r < depth_of_peg` — this keeps all disks
physically grounded regardless of which peg they are on.

This separation of concerns — *recursion for the algorithm, iteration for
the display* — is a clean illustration of when to reach for each tool.

---

## Usage

### Python

```bash
# Default — 5 disks
python3 hanoi.py

# Custom disk count (3–7 recommended for readability)
python3 hanoi.py 4
python3 hanoi.py 7
```

**Requirements:** Python 3.6+, ANSI-capable terminal.

### Bash

```bash
chmod +x hanoi.sh

# Default — 5 disks
./hanoi.sh

# Custom disk count
./hanoi.sh 4
./hanoi.sh 7
```

**Requirements:** Bash 4+, `bc`, `seq` — present in every mainstream Linux distro base install.

---

## Implementation notes

### Python (`hanoi.py`)

- Three pegs are Python lists used as stacks (`append` / `pop`)
- `render()` iterates rows and pegs with `for` loops, building lines into
  a list before printing atomically after a `clear`
- Gravity-based indexing: `if row < len(peg): d = peg[row]`

### Bash (`hanoi.sh`)

- Bash has no 2D arrays — each peg is a flat indexed array (`peg_0`,
  `peg_1`, `peg_2`) with a companion integer depth counter
- `push` / `pop` use `eval` to dispatch on the peg index at runtime
- `hanoi()` recurses via direct function calls (no subshells), so the
  call-stack depth equals `n` — same as Python
- Disk blocks are rendered with `printf '█%.0s' $(seq 1 width)`

---

## RISC-V portability notes

Both scripts were written with the LFX RISC-V porting initiative in mind:

- **No compiled extensions** — pure interpreter, no native wheels or shared libs
- **No external packages** — only shell builtins / stdlib
- **ANSI escape sequences** — universally supported, no curses dependency
- Both run unmodified on any RISC-V board with a standard Linux userland

---

## License

MIT
