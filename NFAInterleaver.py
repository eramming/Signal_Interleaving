from typing import Dict
from NFA import NFA
from Node import Node


class NFAInterleaver:

    def __init__(self, nfa1: NFA, nfa2: NFA):
        self.nfa1: NFA = nfa1
        self.nfa2: NFA = nfa2


    def interleave(self) -> 'NFA':
        alphabet = self.nfa1.alphabet.union(self.nfa2.alphabet)
        start_name: str = f"{self.nfa1.start.name},{self.nfa2.start.name[1:]}"
        start: Node = None
        states: Dict[str, Node] = {}
        for i in self.nfa1.states:
            for j in self.nfa2.states:
                name = f"{i.name},{j.name[1:]}"
                n: Node = Node(name, i.is_accept and j.is_accept)
                if name == start_name:
                    start = n
                self.interleave_edges()
                states[name] = n
        return NFA(set(states.values()), start, alphabet)
    

    def interleave_edges(self, n1: Node, n2: Node) -> None:
        pass