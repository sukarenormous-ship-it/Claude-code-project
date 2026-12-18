"""ทดสอบอัลกอริทึมใน graphcore บนกราฟเล็กที่รู้คำตอบ

    python3 -m unittest discover -s .claude/skills/graph-review/tests
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import graphcore as g  # noqa: E402


class Reachability(unittest.TestCase):
    def test_reachable_from_root(self):
        adj = {"a": ["b"], "b": ["c"], "d": ["a"]}
        self.assertEqual(g.reachable(adj, ["a"]), {"a", "b", "c"})

    def test_reverse(self):
        adj = {"a": ["b", "c"], "b": ["c"]}
        rev = g.reverse(adj)
        self.assertEqual(sorted(rev["c"]), ["a", "b"])
        self.assertEqual(rev["a"], [])


class Cycles(unittest.TestCase):
    def test_scc_finds_cycle_and_singletons(self):
        adj = {"a": ["b"], "b": ["c"], "c": ["a", "d"], "d": []}
        comps = {frozenset(c) for c in g.strongly_connected_components(adj)}
        self.assertIn(frozenset({"a", "b", "c"}), comps)
        self.assertIn(frozenset({"d"}), comps)

    def test_cycles_ignore_acyclic_singletons(self):
        adj = {"a": ["b"], "b": []}
        self.assertEqual(g.cycles(adj), [])

    def test_self_loop_is_cycle(self):
        self.assertEqual(g.cycles({"a": ["a"]}), [["a"]])

    def test_deep_chain_does_not_hit_recursion_limit(self):
        n = 5000
        adj = {i: [i + 1] for i in range(n)}
        adj[n] = [0]
        self.assertEqual(len(g.cycles(adj)[0]), n + 1)


class Topo(unittest.TestCase):
    def test_order_respects_edges(self):
        adj = {"c": ["d"], "a": ["b", "c"], "b": ["d"]}
        order = g.topological_order(adj)
        pos = {n: i for i, n in enumerate(order)}
        for u, vs in adj.items():
            for v in vs:
                self.assertLess(pos[u], pos[v])

    def test_cycle_raises_with_cycle(self):
        with self.assertRaises(g.CycleError) as ctx:
            g.topological_order({"a": ["b"], "b": ["a"]})
        self.assertEqual({frozenset(c) for c in ctx.exception.cycles}, {frozenset({"a", "b"})})

    def test_longest_path(self):
        # a→b→d และ a→d : ความลึกของ d ต้องเป็น 2 ไม่ใช่ 1
        depth = g.longest_path_lengths({"a": ["b", "d"], "b": ["d"]})
        self.assertEqual(depth, {"a": 0, "b": 1, "d": 2})


class Articulation(unittest.TestCase):
    def test_bridge_node(self):
        # สามเหลี่ยม a-b-c ต่อกับ d ผ่าน c → c คือคอขวด
        adj = {"a": ["b"], "b": ["c"], "c": ["a", "d"]}
        self.assertEqual(g.articulation_points(adj), ["c"])

    def test_root_with_two_children(self):
        adj = {"r": ["x", "y"]}
        self.assertEqual(g.articulation_points(adj), ["r"])

    def test_cycle_has_none(self):
        adj = {"a": ["b"], "b": ["c"], "c": ["a"]}
        self.assertEqual(g.articulation_points(adj), [])


if __name__ == "__main__":
    unittest.main()
