import pygraphviz as pgv

stringify = pgv.testing.stringify


def test_subgraph():
    G = pgv.AGraph()
    G.add_edge(1, 2)
    s = G.add_subgraph((1, 2), label="foo")
    ans = """strict graph { { graph [label=foo]; 1 -- 2; } }"""
    assert stringify(G) == ans


def test_subgraph_cluster():
    G = pgv.AGraph(label="foo")
    s = G.subgraph("cluster_a", label="<Hello<BR/>World>")
    s.add_node("sa")
    G.add_node("a")
    ans = """strict graph { graph [label=foo];
             { graph [label=<Hello<BR/>World>]; sa; }
             a; }"""
    assert stringify(G) == " ".join(ans.split())


def test_subgraph_cluster_attribute():
    G = pgv.AGraph()
    s = G.subgraph(name="cluster_a")
    s.node_attr["foo"] = "bar"
    G.add_node("a")
    G.node_attr["foo"] = "baz"
    ans = """strict graph { node [foo=baz];
             subgraph cluster_a {
               node [foo=bar];
             }
             a [foo=""]; }"""
    assert stringify(G) == " ".join(ans.split())


def test_subgraph_node_and_edge_defaults():
    G = pgv.AGraph()
    G.node_attr["color"] = "black"
    group = G.add_subgraph(name="group", color="gray")
    group.node_attr["color"] = "blue"
    group.edge_attr["color"] = "red"
    group.add_edge("a", "b")
    other = G.add_subgraph(name="other")
    other.add_edge("c", "d")

    for graph in (G, pgv.AGraph(G.string())):
        group = graph.get_subgraph("group")
        assert group.graph_attr["color"] == "gray"
        assert group.node_attr["color"] == "blue"
        assert group.edge_attr["color"] == "red"
        assert graph.get_node("a").attr["color"] == "blue"
        assert graph.get_edge("a", "b").attr["color"] == "red"
        assert graph.get_node("c").attr["color"] == "black"
        assert graph.get_edge("c", "d").attr["color"] == ""
