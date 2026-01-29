from searchalgorithms.base import SearchAlgorithmBase


class dfs(SearchAlgorithmBase):
    def __init__(self) -> None:
        super().__init__()

    def reset(self, grid, start, goal):
        super().reset(grid, start, goal)
        self._parent_map = {}

    def step(self):
        # check if the frontier is empty (goal not found)
        if not self._frontier:
            raise Exception("no solution found")

        current_node, h, g, parent = self._frontier.pop()

        if current_node in self._explored:
            return

        self._explored.append(current_node)
        self._parent_map[current_node] = parent

        current_depth = self._depth_map.get(current_node, 0)
        self._max_depth = max(self._max_depth, current_depth)

        self._max_nodes_in_memory = max(
            self._max_nodes_in_memory, len(self._explored) + len(self._frontier)
        )
        self._max_frontier_size = max(self._max_frontier_size, len(self._frontier))

        if current_node == self._goal:
            self._done = True
            self._path = self.reconstruct_path()
            self._cost = g
            return

        for neighbor in self.get_neighbors(current_node):
            if neighbor not in self._depth_map:
                new_depth = current_depth + 1
                self._depth_map[neighbor] = new_depth
                self._frontier.append((neighbor, 0, new_depth, current_node))

    def get_neighbors(self, current_node):
        row, col = current_node
        results = []

        # Define the 4 directions
        # I tried finding out the order which was used for the GIFs.
        # This seems to be it
        directions = [
            (-1, 0),  # Up
            (0, -1),  # Left
            (1, 0),  # Down
            (0, 1),  # Right
        ]

        for dr, dc in directions:
            r, c = row + dr, col + dc

            # stay inside the 33x33 grid
            if 0 <= r < 33 and 0 <= c < 33:
                # only add if it's NOT a wall
                if self._grid[r][c] != 1:
                    results.append((r, c))

        return results

    def reconstruct_path(self):
        """Backtracks from goal to start using the parent map."""
        path = []
        curr = self._goal

        # Walk backwards until we reach the start
        while curr != self._start:
            path.append(curr)
            curr = self._parent_map[curr]

        path.append(self._start)
        return path[::-1]  # Reverse to get start -> goal
