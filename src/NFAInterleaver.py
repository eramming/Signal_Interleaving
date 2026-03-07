from typing import Dict, Set
from NFA import NFA
from Node import Node
from functools import reduce


class NFAInterleaver:

    def __init__(self, nfa1: NFA, nfa2: NFA):
        self.nfa1: NFA = nfa1
        self.nfa2: NFA = nfa2
        self.alphabet: Set[str] = nfa1.alphabet.union(nfa2.alphabet)
        self.cartesian_states: Dict[str, Node] = self.generate_states()
        self.start: Node = self.get_start_state()
        self.interleave_edges()
        self.add_noise_states()
        self.set_full_trans()

    def build(self) -> NFA:
        build_cost = reduce(lambda acc, x: 1 + x.build_cost + acc, self.cartesian_states.values(), 0)
        build_cost += self.nfa1.build_cost + self.nfa2.build_cost
        return NFA(set(self.cartesian_states.values()), self.start, self.alphabet, build_cost)

    def generate_states(self) -> 'NFA':
        states: Dict[str, Node] = {}
        for n1 in self.nfa1.states:
            for n2 in self.nfa2.states:
                name = self.get_cartesian_name(n1, n2)
                n: Node = Node(name, n1.is_accept and n2.is_accept)
                states[name] = n
        return states
    
    def get_start_state(self) -> None:
        return self.get_cartesian_node(self.nfa1.start, self.nfa2.start)
    
    def get_cartesian_node(self, n1: Node, n2: Node) -> Node:
        return self.cartesian_states[self.get_cartesian_name(n1, n2)]

    def get_cartesian_name(self, n1: Node, n2: Node) -> str:
        return f"p{n1.name[1:]}q{n2.name[1:]}"
    
    def interleave_edges(self) -> None:
        for n1 in self.nfa1.states:
            for n2 in self.nfa2.states:
                self.make_edge(n1, n2)

    def make_edge(self, n1: Node, n2: Node) -> None:
        n1n2: Node = self.get_cartesian_node(n1, n2)
        for chr in self.nfa1.alphabet:
            for n1_next in n1.get_transition_on(chr):
                n1n2.add_edge(self.get_cartesian_node(n1_next, n2), chr)
        for chr in self.nfa2.alphabet:
            for n2_next in n2.get_transition_on(chr):
                n1n2.add_edge(self.get_cartesian_node(n1, n2_next), chr)

    def add_noise_states(self) -> None:
        pre: str = "pre_noise"
        post: str = "post_noise"
        pre_noise: Node = Node(pre, False)
        post_noise: Node = Node(post, True)
        pre_noise.add_edge(self.start, "")
        for accept_state in [n for n in self.cartesian_states.values() if n.is_accept]:
            accept_state.add_edge(post_noise, "")
        for chr in self.alphabet:
            pre_noise.add_edge(pre_noise, chr)
            post_noise.add_edge(post_noise, chr)

        self.cartesian_states[pre] = pre_noise
        self.cartesian_states[post] = post_noise
        self.start = pre_noise

    def set_full_trans(self) -> None:
        for n1n2 in self.cartesian_states.values():
            n1n2.set_full_transitions(self.alphabet)


