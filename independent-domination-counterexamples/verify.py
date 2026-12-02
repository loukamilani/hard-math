"""Check the base graph and lift its witnesses to uniform blow-ups."""

from argparse import ArgumentParser
from pathlib import Path


LITERALS = frozenset(range(30))
CLAUSES = frozenset(range(30, 50))
LITERAL_PAIRS = [(u, u + 1) for u in range(0, 30, 2)]
# The witness in Section 4 of arXiv:2609.10783v1.
DOMINATING_SET = {0, 2, 5, 7, 8, 13, 15, 30, 31, 32, 33, 35, 37, 42, 46, 48}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_graph(edges, order, degree):
    neighbors = [set() for _ in range(order)]
    for u, v in edges:
        require(0 <= u < v < order, f"Invalid edge {(u, v)}")
        require(v not in neighbors[u], f"Duplicate edge {(u, v)}")
        neighbors[u].add(v)
        neighbors[v].add(u)
    require(all(len(adjacent) == degree for adjacent in neighbors), "Wrong degree")

    visited = {0}
    pending = [0]
    while pending:
        new_vertices = neighbors[pending.pop()] - visited
        visited.update(new_vertices)
        pending.extend(new_vertices)
    require(len(visited) == order, "Graph is disconnected")
    return neighbors


def check_witnesses(neighbors, independent_set, matching):
    require(
        all(neighbors[v].isdisjoint(independent_set) for v in independent_set),
        "The vertex witness is not independent",
    )
    require(
        all(
            v in independent_set or adjacent & independent_set
            for v, adjacent in enumerate(neighbors)
        ),
        "The vertex witness does not dominate the graph",
    )

    endpoints = set()
    for u, v in matching:
        require(v in neighbors[u], f"Matching edge {(u, v)} is absent")
        require(u not in endpoints and v not in endpoints, "Matching edges intersect")
        endpoints.update((u, v))
    unmatched = set(range(len(neighbors))) - endpoints
    require(
        all(neighbors[v].isdisjoint(unmatched) for v in unmatched),
        "The matching is not maximal",
    )


def has_small_independent_dominating_set(neighbors, limit):
    closed = [
        sum(1 << u for u in adjacent | {v})
        for v, adjacent in enumerate(neighbors)
    ]
    all_vertices = (1 << len(neighbors)) - 1
    max_coverage = max(mask.bit_count() for mask in closed)

    def search(undominated, budget):
        if undominated == 0:
            return True
        if undominated.bit_count() > budget * max_coverage:
            return False

        # Any completion must dominate this vertex. Candidates already
        # dominated belong to the current set or are adjacent to it.
        vertex = (undominated & -undominated).bit_length() - 1
        choices = closed[vertex] & undominated
        while choices:
            choice = choices & -choices
            added = choice.bit_length() - 1
            if search(undominated & ~closed[added], budget - 1):
                return True
            choices ^= choice
        return False

    return search(all_vertices, limit)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--copies", type=int, help="Use this many copies per vertex")
    args = parser.parse_args()
    if args.copies is not None and args.copies < 1:
        parser.error("--copies must be a positive integer")

    edge_file = Path(__file__).with_name("base.edgelist")
    edges = [tuple(map(int, line.split())) for line in edge_file.read_text().splitlines()]
    base = check_graph(edges, order=50, degree=3)
    for v in LITERALS:
        require((base[v] & LITERALS) == {v ^ 1}, f"Wrong literal pair at {v}")
    for v in CLAUSES:
        require(base[v] <= LITERALS, f"Clause {v} has a clause neighbor")
    check_witnesses(base, DOMINATING_SET, LITERAL_PAIRS)
    require(
        not has_small_independent_dominating_set(base, len(DOMINATING_SET) - 1),
        "Found a smaller independent dominating set in the base graph",
    )

    copy_counts = (1, 2, 3) if args.copies is None else (args.copies,)
    print("Copies  Vertices  Degree  i(G)  mu*(G)  Gap")
    for t in copy_counts:
        order = len(base) * t
        degree = 3 * t
        lifted_edges = (
            (u * t + i, v * t + j)
            for u, v in edges for i in range(t) for j in range(t)
        )
        independent_set = {v * t + i for v in DOMINATING_SET for i in range(t)}
        matching = [(u * t + i, v * t + i) for u, v in LITERAL_PAIRS for i in range(t)]
        check_witnesses(check_graph(lifted_edges, order, degree), independent_set, matching)
        i_value, mu_value = len(independent_set), len(matching)
        gap = i_value - mu_value
        print(f"{t:>6}  {order:>8}  {degree:>6}  {i_value:>4}  {mu_value:>6}  {gap:>3}")


if __name__ == "__main__":
    main()
