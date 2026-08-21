def viz_grid(colored_in, mode="ij"):
    if mode == "xy":
        colored_in = [(c[1], c[0]) for c in colored_in]

    min_i = min(c[0] for c in colored_in)
    min_j = min(c[1] for c in colored_in)

    max_i = max(c[0] + 1 for c in colored_in)
    max_j = max(c[1] + 1 for c in colored_in)

    grid = []
    for i in range(max_i - min_i + 2):
        grid.append(["."] * (max_j - min_j + 2))

    for i, j in colored_in:
        grid[i - min_i + 1][j - min_j + 1] = "#"

    return (min_i, min_j), grid
