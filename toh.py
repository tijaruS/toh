import time, sys, os

N_DISKS    = 5
DELAY      = 0.45
PEG_LABELS = ["A", "B", "C"]
COLORS = [
    "\033[91m", "\033[93m", "\033[92m",
    "\033[94m", "\033[95m", "\033[96m",
]
RESET = "\033[0m"
BOLD  = "\033[1m"

pegs  = [list(range(N_DISKS, 0, -1)), [], []]
moves = 0


def render(from_peg=None, to_peg=None, disk=None):
    """
    ITERATIVE render loop.
    For every display row (top → bottom) and every peg (left → right),
    we compute which disk — if any — sits at that height using gravity-based
    indexing: row 0 of a peg = the bottom-most disk.
    """
    global moves
    col_width = N_DISKS * 2 + 3   # wide enough for the biggest disk + padding
    pole_col  = col_width // 2     # character column of the pole within each cell

    lines = []
    lines.append(
        f"{BOLD}  Tower of Hanoi — {N_DISKS} disks   Move {moves:>3}{RESET}"
    )
    if from_peg is not None:
        arrow = f"{COLORS[disk % len(COLORS)]}disk {disk}{RESET}"
        lines.append(f"  {arrow}  {PEG_LABELS[from_peg]} → {PEG_LABELS[to_peg]}")
    else:
        lines.append("  Starting position")
    lines.append("")

    # ITERATION — outer loop: display rows, top (row N_DISKS-1) down to base (row 0)
    for row in range(N_DISKS - 1, -1, -1):
        row_str = "  "

        # ITERATION — inner loop: left peg → middle → right
        for peg in pegs:
            # Gravity-stack: peg[0] is the bottom disk, peg[-1] is the top.
            # Display row 0 = floor of the peg column.
            # A disk exists at this display row when row < len(peg).
            if row < len(peg):
                d     = peg[row]              # disk size at this height
                ch    = "█"
                half  = d                     # half-width in chars
                pad_l = pole_col - half
                pad_r = col_width - pole_col - half
                color = COLORS[d % len(COLORS)]
                row_str += " " * pad_l + color + ch * (half * 2) + RESET + " " * pad_r
            else:
                # Empty slot — just the pole
                row_str += " " * pole_col + "│" + " " * (col_width - pole_col - 1)

            row_str += "  "   # gap between peg columns

        lines.append(row_str)

    # Base platform — ITERATION over pegs
    base_str = "  "
    for _ in pegs:
        base_str += "═" * col_width + "  "
    lines.append(base_str)

    # Peg labels — ITERATION over labels
    label_str = "  "
    for label in PEG_LABELS:
        label_str += label.center(col_width) + "  "
    lines.append(label_str)

    lines.append("")
    lines.append(
        f"  Optimal moves for {N_DISKS} disks = 2^{N_DISKS} − 1 = {2**N_DISKS - 1}"
    )

    os.system("clear" if os.name == "posix" else "cls")
    print("\n".join(lines))


def hanoi(n, src, dst, aux):
    """
    RECURSIVE 
    Base case  (n == 1): move the single disk directly.
    Recursive  step:
      1. Move top (n-1) disks from src → aux   (recursion)
      2. Move the nth disk from src → dst       (base action)
      3. Move (n-1) disks from aux → dst        (recursion)

    Call-tree depth = n  →  total moves = 2^n − 1  (optimal).
    """
    global moves

    if n == 1:
        # ── BASE CASE ─────────────────────────────────────────────────────
        disk = pegs[src][-1]
        pegs[src].pop()
        pegs[dst].append(disk)
        moves += 1
        render(from_peg=src, to_peg=dst, disk=disk)
        time.sleep(DELAY)
        return

    # ── RECURSIVE STEP 1: expose the bottom disk ───────────────────────────
    hanoi(n - 1, src, aux, dst)

    # ── BASE ACTION at this recursion depth ───────────────────────────────
    disk = pegs[src][-1]
    pegs[src].pop()
    pegs[dst].append(disk)
    moves += 1
    render(from_peg=src, to_peg=dst, disk=disk)
    time.sleep(DELAY)

    # ── RECURSIVE STEP 2: stack n-1 disks onto the moved disk ─────────────
    hanoi(n - 1, aux, dst, src)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            N_DISKS = int(sys.argv[1])
            pegs    = [list(range(N_DISKS, 0, -1)), [], []]
        except ValueError:
            print("Usage: python3 hanoi.py [num_disks]")
            sys.exit(1)

    render()
    time.sleep(DELAY * 2)
    hanoi(N_DISKS, 0, 2, 1)

    print(f"\n  ✓  Solved in {moves} moves (optimal: {2**N_DISKS - 1})\n")
