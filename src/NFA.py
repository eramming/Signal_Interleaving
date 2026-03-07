from typing import Set
from Node import Node
from logging import getLogger, Logger


LOG: Logger = getLogger(f"src.{__name__}")


class NFA:

    def __init__(self, states: Set[Node], start: Node, alphabet: Set[str], build_cost: int):
        self.states: Set[Node] = states
        self.start: Node = start
        self.alphabet: Set[str] = alphabet
        self.accept_states: Set[Node] = set([n for n in states if n.is_accept])
        self.time_complexity: int = 0
        self.build_cost: int = build_cost

    def evaluate(self, input: str) -> bool:
        self.time_complexity = 0
        LOG.debug(f"All states: {self.states}")
        reachable_states: Set[Node] = set([self.start])
        LOG.debug(f"Start State: {reachable_states}")
        for chr in input:
            next_states: Set[Node] = set()
            for n in reachable_states:
                self.time_complexity += 1
                next_states = next_states.union(n.get_transition_on(chr))
            reachable_states = next_states
            LOG.debug(f"Sym: {chr}\tReachable states: {reachable_states}")
        LOG.debug(f"Accept states: {self.accept_states}\n")
        return any([n.is_accept for n in reachable_states])
