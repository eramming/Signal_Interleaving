from typing import Set
from Node import Node


class NFA:

    def __init__(self, states: Set[Node], start: Node, alphabet: Set[str], ):
        self.states: Set[Node] = states
        self.start: Node = start
        self.alphabet: Set[str] = alphabet
        self.accept_states: Set[Node] = set([n for n in states if n.is_accept])

    def evaluate(self, input: str) -> bool:
        print(f"All states: {self.states}")
        reachable_states: Set[Node] = set([self.start])
        print(f"Start State: {reachable_states}")
        for chr in input:
            next_states: Set[Node] = set()
            for n in reachable_states:
                next_states = next_states.union(n.get_transition_on(chr))
            reachable_states = next_states
            print(f"Sym: {chr}\tReachable states: {reachable_states}")
        print(f"Accept states: {self.accept_states}\n")
        return any([n.is_accept for n in reachable_states])
