from searchalgorithms.base import SearchAlgorithmBase


class gbfs(SearchAlgorithmBase):
    def __init__(self) -> None:
        super().__init__()

    def reset(self, grid, start, goal):
        super().reset(grid, start, goal)
        # this map is used to create the path when the goal has been reached
        # key: current node; value: parent node
        self._parent_map = {}

    def step(self):
        # check if the frontier is empty (goal not found)
        if not self._frontier:
            self._done = True
            return

        # priority selection
        self._frontier.sort(key=lambda x: x[1])  # Sort by h
        current_node, h, g, parent = self._frontier.pop(0)  # select the lowest h

        # check if the current node has already been explored
        if current_node in self._explored:
            return

        # state update
        self._explored.append(current_node)
        self._parent_map[current_node] = parent

        # metric updates
        current_depth = self._depth_map.get(current_node, 0)
        self._max_depth = max(self._max_depth, current_depth)
        self._max_nodes_in_memory = max(
            self._max_nodes_in_memory, len(self._explored) + len(self._frontier)
        )
        self._max_frontier_size = max(self._max_frontier_size, len(self._frontier))

        # goal check
        if current_node == self._goal:
            # this is trivial
            self._done = True
            self._path = self.reconstruct_path()
            self._cost = g
            return

        # neighbor expansion
        for neighbor in self.get_neighbors(current_node):
            # check if the neighbor has been explored already or
            # if it is already in the frontier:
            # All nodes (frontier and expanded) have been inserted
            # into the depth_map and therefore can be used to efficiently
            # check the condition
            if neighbor not in self._depth_map:
                # calculate h using the manhattan distance to the goal
                h = abs(neighbor[0] - self._goal[0]) + abs(neighbor[1] - self._goal[1])
                new_depth = current_depth + 1
                self._depth_map[neighbor] = new_depth
                # we can use new_depth as the value for the cost g, because
                # every step has a cost of 1 in the example/test mazes
                self._frontier.append((neighbor, h, new_depth, current_node))

    def get_neighbors(self, current_node):
        """Returns a list of coordinates which are neighbors of the current node"""
        row, col = current_node
        results = []

        # Define the 4 directions: Up, Down, Left, Right
        # These directions are the same as used in the GIFs (I think so at least)
        directions = [
            (-1, 0),  # Up
            (0, -1),  # Left
            (1, 0),  # Down
            (0, 1),  # Right
        ]

        for dr, dc in directions:
            r, c = row + dr, col + dc
            # stay inside the grid
            if 0 <= r < self._grid.shape[0] and 0 <= c < self._grid.shape[1]:
                # only add if it's NOT a wall
                if self._grid[r][c] != 1:
                    results.append((r, c))

        return results

    def reconstruct_path(self):
        """
        Backtracks from goal to start using the parent map.

        Returns the path starting from the goal. This is the same
        behaviour as in the GIFs. If it should begin at the start,
        the list can be reversed with path = path[::-1]
        """
        path = []
        curr = self._goal

        # Walk backwards until we reach the start
        while curr != self._start:
            path.append(curr)
            curr = self._parent_map[curr]

        path.append(self._start)
        return path

    # def __init__(self) -> None:
    #     super().__init__()

    # def reset(self, grid, start, goal):
    #     super().reset(grid, start, goal)
    #     self._parent_map = {}

    # def step(self):
    #     # check if the frontier is empty (goal not found)
    #     if not self._frontier:
    #         raise Exception("no solution found")

    #     self._frontier.sort(key=lambda x: x[1])  # Sort by h
    #     current_node, h, g, parent = self._frontier.pop(0)

    #     if current_node in self._explored:
    #         return

    #     self._explored.append(current_node)
    #     self._parent_map[current_node] = parent

    #     current_depth = self._depth_map.get(current_node, 0)
    #     self._max_depth = max(self._max_depth, current_depth)

    #     self._max_nodes_in_memory = max(
    #         self._max_nodes_in_memory, len(self._explored) + len(self._frontier)
    #     )
    #     self._max_frontier_size = max(self._max_frontier_size, len(self._frontier))

    #     if current_node == self._goal:
    #         self._done = True
    #         self._path = self.reconstruct_path()
    #         self._cost = g
    #         return

    #     for neighbor in self.get_neighbors(current_node):
    #         if neighbor not in self._depth_map:
    #             new_depth = current_depth + 1
    #             self._depth_map[neighbor] = new_depth
    #             h = abs(neighbor[0] - self._goal[0]) + abs(neighbor[1] - self._goal[1])
    #             self._frontier.append((neighbor, h, new_depth, current_node))

    # def get_neighbors(self, current_node):
    #     row, col = current_node
    #     results = []

    #     # Define the 4 directions: Up, Down, Left, Right
    #     directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    #     for dr, dc in directions:
    #         r, c = row + dr, col + dc

    #         # stay inside the 33x33 grid
    #         if 0 <= r < 33 and 0 <= c < 33:
    #             # only add if it's NOT a wall
    #             if self._grid[r][c] != 1:
    #                 results.append((r, c))

    #     return results

    # def reconstruct_path(self):
    #     """Backtracks from goal to start using the parent map."""
    #     path = []
    #     curr = self._goal

    #     # Walk backwards until we reach the start
    #     while curr != self._start:
    #         path.append(curr)
    #         curr = self._parent_map[curr]

    #     path.append(self._start)
    #     return path[::-1]  # Reverse to get start -> goal
