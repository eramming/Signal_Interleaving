from typing import Dict, Set
from Node import Node


class NFA:

    def __init__(self, states: Set[Node], start: Node, alphabet: Set[str], ):
        self.states: Set[Node] = states
        self.start: Node = start
        self.alphabet: Set[str] = alphabet

    def evaluate(self, input: str) -> bool:
        print(f"All states: {self.states}")
        reachable_states: Set[Node] = set([self.start])
        for chr in input:
            print(f"Reachable states: {reachable_states}")
            next_states: Set[Node] = set()
            for n in reachable_states:
                next_states = next_states.union(n.get_transition_on(chr))
            reachable_states = next_states
        print(f"Final reachable states: {reachable_states}")
        return any([n.is_accept for n in reachable_states])
    
    
    @staticmethod
    def interleave(nfa1: 'NFA', nfa2: 'NFA') -> 'NFA':
        alphabet = nfa1.alphabet.union(nfa2.alphabet)
        start_name: str = f"{nfa1.start.name},{nfa2.start.name[1:]}"
        start: Node = None
        states: Dict[str, Node] = {}
        for i in nfa1.states:
            for j in nfa2.states:
                name = f"{i.name},{j.name[1:]}"
                n: Node = Node(name, i.is_accept and j.is_accept)
                if name == start_name:
                    start = n
                NFA.interleave_edges(nfa1, nfa2)
                states[name] = n
        return NFA(set(states.values()), start, alphabet)
    

    @staticmethod
    def interleave_edges(states1: 'NFA', nfa2: 'NFA') -> None:
        raise NotImplementedError()