# Created and owned by Shoukhin.
import unittest
import itertools
from tool import solve
def l(i,a,b,c):return {"id":i,"source":a,"destination":b,"capacity":c}
class Tests(unittest.TestCase):
    def test_bottleneck(self):
        r=solve(["s","a","t"],[l("a","s","a",8),l("b","a","t",5),l("c","s","t",2)],"s","t")
        self.assertEqual(r["maximum_flow"],7)
        self.assertEqual(r["minimum_cut"]["capacity"],7)
    def test_parallel(self):
        r=solve(["s","t"],[l("a","s","t",3),l("b","s","t",4),l("c","t","s",9)],"s","t")
        self.assertEqual(r["maximum_flow"],7)
        self.assertEqual([x["flow"] for x in r["links"]],[3,4,0])
    def test_disconnected(self):
        self.assertEqual(solve(["s","a","t"],[l("a","s","a",1)],"s","t")["maximum_flow"],0)
    def test_zero(self):
        self.assertEqual(solve(["s","t"],[l("a","s","t",0)],"s","t")["maximum_flow"],0)
    def test_reroute(self):
        links=[l("a","s","a",1),l("b","s","b",1),l("c","a","c",1),l("d","a","d",1),l("e","b","c",1),l("f","c","t",1),l("g","d","t",1)]
        self.assertEqual(solve(["s","a","b","c","d","t"],links,"s","t")["maximum_flow"],2)
    def test_invariants(self):
        nodes=["s","a","b","t"];links=[l("a","s","a",5),l("b","s","b",3),l("c","a","b",2),l("d","b","a",4),l("e","a","t",3),l("f","b","t",5)]
        r=solve(nodes,links,"s","t")
        for x in r["links"]:self.assertTrue(0<=x["flow"]<=x["capacity"])
        for n in nodes:
            net=sum(x["flow"] for x in r["links"] if x["source"]==n)-sum(x["flow"] for x in r["links"] if x["destination"]==n)
            self.assertEqual(net,r["maximum_flow"] if n=="s" else -r["maximum_flow"] if n=="t" else 0)
        cuts=[]
        for flags in itertools.product([False,True],repeat=2):
            side={"s"}|{x for x,v in zip(["a","b"],flags) if v}
            cuts.append(sum(x["capacity"] for x in links if x["source"] in side and x["destination"] not in side))
        self.assertEqual(r["maximum_flow"],min(cuts))
        self.assertEqual(r["minimum_cut"]["capacity"],min(cuts))
        self.assertEqual(r,solve(nodes[::-1],links[::-1],"s","t"))
    def test_invalid(self):
        for links in ([l("a","s","t",True)],[l("a","s","t",-1)],[l("a","s","x",1)],[l("a","s","s",1)],[l("a","s","t",1)]*2):
            with self.assertRaises(ValueError):solve(["s","t"],links,"s","t")
        with self.assertRaises(ValueError):solve(["s","t"],[],"s","s")
