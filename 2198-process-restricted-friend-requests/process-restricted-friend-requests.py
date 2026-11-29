class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        res = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                res.append(True)
                continue

            valid = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                if (root_u == root_x and root_v == root_y) or (root_u == root_y and root_v == root_x):
                    valid = False
                    break

            if valid:
                parent[root_u] = root_v
                res.append(True)
            else:
                res.append(False)

        return res