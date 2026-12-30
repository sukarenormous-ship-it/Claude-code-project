"""Graph algorithms used by graph-review — pure stdlib, nothing to install

Every graph in this file is an adjacency dict: {node: iterable of target nodes}
A node that is only a target (no key of its own) exists and has no outgoing edges

Every function is iterative (not recursive) so large graphs do not hit the recursion limit
"""

from collections import deque


def nodes_of(adj):
    """All nodes, both keys and those appearing as targets, in order of first appearance"""
    seen = {}
    for u, vs in adj.items():
        seen.setdefault(u, None)
        for v in vs:
            seen.setdefault(v, None)
    return list(seen)


def reverse(adj):
    """Reverse every edge"""
    rev = {u: [] for u in nodes_of(adj)}
    for u, vs in adj.items():
        for v in vs:
            rev[v].append(u)
    return rev


def reachable(adj, roots):
    """All nodes reachable from roots (including the roots) — BFS"""
    seen = set()
    queue = deque()
    for r in roots:
        if r not in seen:
            seen.add(r)
            queue.append(r)
    while queue:
        u = queue.popleft()
        for v in adj.get(u, ()):
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return seen


def strongly_connected_components(adj):
    """Tarjan SCC (iterative); returns a list of lists, each SCC in discovery order

    An SCC with more than 1 node, or a single node with a self-loop = a cycle
    """
    index = {}
    low = {}
    on_stack = set()
    stack = []
    result = []
    counter = 0

    for start in nodes_of(adj):
        if start in index:
            continue
        index[start] = low[start] = counter
        counter += 1
        stack.append(start)
        on_stack.add(start)
        work = [(start, iter(adj.get(start, ())))]
        while work:
            u, it = work[-1]
            advanced = False
            for v in it:
                if v not in index:
                    index[v] = low[v] = counter
                    counter += 1
                    stack.append(v)
                    on_stack.add(v)
                    work.append((v, iter(adj.get(v, ()))))
                    advanced = True
                    break
                if v in on_stack:
                    low[u] = min(low[u], index[v])
            if advanced:
                continue
            work.pop()
            if work:
                parent = work[-1][0]
                low[parent] = min(low[parent], low[u])
            if low[u] == index[u]:
                comp = []
                while True:
                    w = stack.pop()
                    on_stack.discard(w)
                    comp.append(w)
                    if w == u:
                        break
                comp.reverse()
                result.append(comp)
    return result


def cycles(adj):
    """Only SCCs that are real cycles (more than 1 node, or a self-loop)"""
    out = []
    for comp in strongly_connected_components(adj):
        if len(comp) > 1 or comp[0] in adj.get(comp[0], ()):
            out.append(comp)
    return out


class CycleError(ValueError):
    """Topological sort is impossible because the graph has cycles — .cycles says which"""

    def __init__(self, found):
        super().__init__(f"graph has {len(found)} cycle(s)")
        self.cycles = found


def topological_order(adj):
    """Order nodes so every edge u→v has u before v (Kahn) — raises CycleError if there is a cycle

    When several nodes are ready at once, pick by order of appearance in adj so the result is stable
    """
    nodes = nodes_of(adj)
    position = {n: i for i, n in enumerate(nodes)}
    indeg = {n: 0 for n in nodes}
    for u in adj:
        for v in adj[u]:
            indeg[v] += 1
    ready = sorted((n for n in nodes if indeg[n] == 0), key=position.get)
    ready = deque(ready)
    order = []
    while ready:
        u = ready.popleft()
        order.append(u)
        newly = []
        for v in adj.get(u, ()):
            indeg[v] -= 1
            if indeg[v] == 0:
                newly.append(v)
        ready.extend(sorted(newly, key=position.get))
    if len(order) != len(nodes):
        raise CycleError(cycles(adj))
    return order


def longest_path_lengths(adj):
    """For a DAG: length (edge count) of the longest path *arriving at* each node

    Measures "how many layers must be known before this concept" when edges are prerequisite → concept
    """
    depth = {}
    for u in topological_order(adj):
        depth.setdefault(u, 0)
        for v in adj.get(u, ()):
            depth[v] = max(depth.get(v, 0), depth[u] + 1)
    return depth


def articulation_points(adj):
    """Articulation points of the graph viewed as undirected

    Removing such a node splits the graph into more pieces = a connectivity bottleneck
    """
    und = {n: set() for n in nodes_of(adj)}
    for u, vs in adj.items():
        for v in vs:
            if u != v:
                und[u].add(v)
                und[v].add(u)
    order = {n: i for i, n in enumerate(und)}
    nbrs = {n: sorted(und[n], key=order.get) for n in und}

    disc = {}
    low = {}
    points = set()
    timer = 0
    for root in und:
        if root in disc:
            continue
        disc[root] = low[root] = timer
        timer += 1
        root_children = 0
        work = [(root, None, iter(nbrs[root]))]
        while work:
            u, parent, it = work[-1]
            advanced = False
            for v in it:
                if v not in disc:
                    disc[v] = low[v] = timer
                    timer += 1
                    if u == root:
                        root_children += 1
                    work.append((v, u, iter(nbrs[v])))
                    advanced = True
                    break
                if v != parent:
                    low[u] = min(low[u], disc[v])
            if advanced:
                continue
            work.pop()
            if parent is not None:
                low[parent] = min(low[parent], low[u])
                if parent != root and low[u] >= disc[parent]:
                    points.add(parent)
        if root_children > 1:
            points.add(root)
    return [n for n in und if n in points]
