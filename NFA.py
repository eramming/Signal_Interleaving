from typing import Set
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
