from typing import Dict, Set
from collections import defaultdict


class Node:

    def __init__(self, name: str, is_accept: bool):
        self.name: str = name
        self.depth_1_transitions: Dict[str, Set[Node]] = defaultdict(set)
        self.full_trans: Dict[str, Set[Node]] = {}
        self.is_accept: bool = is_accept
        self.build_cost: int = 0
    
    def set_full_transitions(self, alphabet: Set[str]) -> None:
        for sym in alphabet:
            self.full_trans[sym] = self.full_trans_on(sym)

    def full_trans_on(self, sym: str) -> Set['Node']:
        return self.dfs_helper(sym, False)
    
    def dfs_helper(self, sym: str, consumed: bool) -> Set['Node']:
        self.build_cost += 1
        next_states: Set[Node] = set()
        if consumed:
            next_states.add(self)
            for n in self.depth_1_transitions[""]:
                next_states = next_states.union(n.dfs_helper(sym, consumed))
        else:
            for n in self.depth_1_transitions[sym]:
                next_states = next_states.union(n.dfs_helper(sym, True))
            for n in self.depth_1_transitions[""]:
                next_states = next_states.union(n.dfs_helper(sym, consumed))
        return next_states
    
    def get_transition_on(self, sym: str) -> Set['Node']:
        return self.full_trans[sym]
    
    def add_edge(self, n: 'Node', sym: str) -> None:
        self.build_cost += 1
        self.depth_1_transitions[sym].add(n)

    def __repr__(self) -> str:
        return self.name
