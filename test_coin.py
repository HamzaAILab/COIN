import unittest
from itertools import combinations
from coin import DATA, run, concepts, stability, nmi


class TestCoin(unittest.TestCase):
    def test_figure3(self):
        r = run(DATA/"figure3.csv")
        self.assertEqual(r["communities"], [list(map(str, range(a,b))) for a,b in
                                            [(1,5),(5,8),(8,13),(13,16)]])
        self.assertEqual({tuple(map(int,c["nodes"])):c["stability"] for c in r["concepts"]},
                         {(1,2,3,4):.875,(4,5):.25,(5,6,7):.625,(6,12):.25,
                          (8,9,10):.25,(8,9,11):.5,(8,10,12):.375,(13,14,15):.875})
        self.assertEqual(len(r["merges"]), 2)
        self.assertEqual(run(DATA/"figure3.csv", samples=1024)["communities"], r["communities"])

    def test_star(self):
        r = run(DATA/"star.csv")
        self.assertEqual(r["communities"], [["16","17","18","19"]])
        self.assertTrue(all(c["stability"] == .5 for c in r["concepts"]))

    def test_karate(self):
        r = run(DATA/"karate.csv", DATA/"karate_labels.csv")
        self.assertEqual((len(r["nodes"]),len(r["edges"])), (34,78))
        self.assertEqual(r["uncovered"], ["10"])
        self.assertEqual(len(r["communities"]), 5)
        self.assertIsNone(r["nmi"])

    def test_nmi(self):
        self.assertAlmostEqual(nmi(dict(enumerate("aabb")),dict(enumerate("1122"))),1)
        self.assertAlmostEqual(nmi(dict(enumerate("aabb")),dict(enumerate("1212"))),0)

    def test_all_five_vertex_graphs(self):
        def subsets(s):
            for k in range(len(s)+1):
                for t in combinations(s,k):
                    yield frozenset(t)
        nodes = set("12345")
        for edges in subsets(list(combinations(sorted(nodes),2))):
            g = {v:set() for v in nodes}
            for a,b in edges:
                g[a].add(b)
                g[b].add(a)
            def derive(s):
                return nodes.intersection(*(g[v]|{v} for v in s))
            expected = {s for s in subsets(nodes) if derive(s)==s}
            self.assertEqual(set(map(frozenset,concepts(g))),expected)
            for c in expected:
                self.assertEqual(stability(g,c),sum(derive(s)==c for s in subsets(c))/2**len(c))
