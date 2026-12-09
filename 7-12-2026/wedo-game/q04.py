total_panel_cols = 70
squares_per_row = 10
total_square_rows = 10

num_cols = 3
player_cols = 1
comp_cols = 1
arrow_cols = 1
space_cols = 1

square_width = total_panel_cols // squares_per_row
slot_sum = num_cols + player_cols + comp_cols + arrow_cols + space_cols
rows_needed = total_square_rows * 1

print(f"Board: {total_square_rows} square rows x {squares_per_row} squares")
print(f"Per square: {num_cols} number + {player_cols} P + {comp_cols} C + {arrow_cols} arrow + {space_cols} space = {square_width} columns")
print(f"Rows needed: {rows_needed}")

def format_square(num, has_p=False, has_c=False, arrow=" "):
    p_char = "P" if has_p else " "
    c_char = "C" if has_c else " "
    return f"{num:>3}{p_char}{c_char}{arrow} "

print(f"Plain: [{format_square(100)}]")
print(f"Both coins and arrow: [{format_square(99, True, True, '↓')}]")

jumps = {
    99: "↓",
    80: "↓",
    58: "↑",
    52: "↓",
    28: "↑",
    17: "↓",
    3: "↑",
    8: "↑",
}

print("\nZigzag board with jump markers:")
for row_idx in range(total_square_rows - 1, -1, -1):
    start = row_idx * squares_per_row + 1
    nums = list(range(start, start + squares_per_row))
    if row_idx % 2 == 1:
        nums.reverse()
    row_str = "".join(format_square(n, arrow=jumps.get(n, " ")) for n in nums)
    print(f"|{row_str}|")

    '''board_cols = 70
jumps_cols = 13
info_cols = 20

squares_per_row = 10
total_square_rows = 10

def format_square(num, has_p=False, has_c=False, arrow=" "):
    p_char = "P" if has_p else " "
    c_char = "C" if has_c else " "
    return f"{num:>3}{p_char}{c_char}{arrow} "

jumps = {
    99: ("↓", 54),
    80: ("↓", 41),
    58: ("↑", 77),
    52: ("↓", 29),
    28: ("↑", 84),
    17: ("↓", 7),
    3:  ("↑", 22),
    8:  ("↑", 30),
}

# Right-hand panel contents per row (rows 0 to 9 from top to bottom)
jumps_panel = [
    "99↓54",
    "",
    "80↓41",
    "",
    "58↑77  52↓29",
    "",
    "",
    "28↑84",
    "17↓7",
    "3↑22   8↑30",
]

info_panel = [
    "  Maya: 13",
    "  Computer: 16",
    "  ↑ Ladder",
    "  ↓ Snake",
    "",
    "",
    "",
    "",
    "",
    "",
]

border = f"+{'-' * board_cols}+{'-' * jumps_cols}+{'-' * info_cols}+"
header = f"|{'Board':<{board_cols}}|{'Jumps':<{jumps_cols}}|{'Game info':<{info_cols}}|"

print("Board: 10 square rows × 10 squares")
print("Per square: 3 number + 1 P + 1 C + 1 arrow + 1 space = 7 columns")
print(f"Plain: [{format_square(100)}]")
print(f"Both coins and arrow: [{format_square(99, True, True, '↓')}]")
print("Zigzag board with jump markers")
print(border)
print(header)
print(border)

for display_idx, row_idx in enumerate(range(total_square_rows - 1, -1, -1)):
    start = row_idx * squares_per_row + 1
    nums = list(range(start, start + squares_per_row))
    if row_idx % 2 == 1:
        nums.reverse()
    board_str = "".join(
        format_square(n, arrow=jumps[n][0] if n in jumps else " ")
        for n in nums
    )
    jump_str = f"{jumps_panel[display_idx]:<{jumps_cols}}"
    info_str = f"{info_panel[display_idx]:<{info_cols}}"
    print(f"|{board_str}|{jump_str}|{info_str}|")

# Empty padding rows below the 10x10 grid to match the console frame height
for _ in range(10):
    print(f"|{' ' * board_cols}|{' ' * jumps_cols}|{' ' * info_cols}|")

print(border)'''