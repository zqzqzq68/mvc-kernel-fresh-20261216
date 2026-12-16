import sys
sys.setrecursionlimit(10000)


def components(adj, mask):
    parts = []
    rest = mask
    while rest:
        seed = rest & -rest
        comp = seed
        frontier = seed
        rest ^= seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            nxt &= rest
            comp |= nxt
            rest ^= nxt
            frontier = nxt
        parts.append(comp)
    return parts


def matching_lb(adj, mask):
    used = 0
    cnt = 0
    m = mask
    while m:
        b = m & -m
        v = b.bit_length() - 1
        m ^= b
        if used & b:
            continue
        nb = adj[v] & mask & ~used
        if nb:
            used |= b | (nb & -nb)
            cnt += 1
    return cnt


def bipartite_cover(adj, mask):
    color = {}
    verts = []
    m = mask
    while m:
        b = m & -m
        verts.append(b.bit_length() - 1)
        m ^= b
    for s in verts:
        if s in color:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            nb = adj[v] & mask
            while nb:
                b = nb & -nb
                u = b.bit_length() - 1
                nb ^= b
                if u in color:
                    if color[u] == color[v]:
                        return None
                else:
                    color[u] = color[v] ^ 1
                    stack.append(u)
    left = [v for v in verts if color[v] == 0]
    match_r = {}

    def augment(v, seen):
        nb = adj[v] & mask
        while nb:
            b = nb & -nb
            u = b.bit_length() - 1
            nb ^= b
            if u in seen:
                continue
            seen.add(u)
            if u not in match_r or augment(match_r[u], seen):
                match_r[u] = v
                return True
        return False

    total = 0
    for v in left:
        if augment(v, set()):
            total += 1
    return total


def solve_mask(adj, mask, best):
    taken = 0
    while True:
        # strip isolated vertices, take neighbours of leaves
        changed = False
        m = mask
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            nb = adj[v] & mask
            if nb == 0:
                mask ^= b
                changed = True
            elif nb & (nb - 1) == 0:
                taken += 1
                mask &= ~nb
                mask &= ~b
                changed = True
                break
        if not changed:
            break
    if mask == 0:
        return taken
    if taken + matching_lb(adj, mask) >= best:
        return best
    parts = components(adj, mask)
    if len(parts) > 1:
        total = taken
        for p in parts:
            total += solve_mask(adj, p, best - total)
            if total >= best:
                return best
        return total
    bp = bipartite_cover(adj, mask)
    if bp is not None:
        return taken + bp
    # branch on a maximum-degree vertex
    v_best, d_best, m = -1, -1, mask
    while m:
        b = m & -m
        v = b.bit_length() - 1
        m ^= b
        d = bin(adj[v] & mask).count("1")
        if d > d_best:
            v_best, d_best = v, d
    v = v_best
    nb = adj[v] & mask
    # branch 1: v in the cover
    r1 = taken + 1 + solve_mask(adj, mask & ~(1 << v), best - taken - 1)
    if r1 < best:
        best = r1
    # branch 2: all neighbours of v in the cover
    r2 = taken + d_best + solve_mask(adj, mask & ~nb & ~(1 << v),
                                     best - taken - d_best)
    return min(best, r2)


def cover_size(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    mask = (1 << n) - 1
    # greedy upper bound
    rest, ub = mask, 0
    while True:
        v_best, d_best, m = -1, 0, rest
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            d = bin(adj[v] & rest).count("1")
            if d > d_best:
                v_best, d_best = v, d
        if d_best == 0:
            break
        ub += 1
        rest &= ~(1 << v_best)
    return solve_mask(adj, mask, ub)


def run(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t, i, out = nums[0], 1, []
    for _ in range(t):
        if i + 1 >= len(nums):
            break
        n, m = nums[i], nums[i + 1]
        i += 2
        edges = []
        for _ in range(m):
            edges.append((nums[i], nums[i + 1]))
            i += 2
        out.append(str(cover_size(n, edges)))
    return "\n".join(out) + ("\n" if out else "")


if __name__ == "__main__":
    sys.stdout.write(run(sys.stdin.read()))

