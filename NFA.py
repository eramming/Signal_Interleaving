from typing import List, Dict, Set, Tuple
import re
from re import Match
from collections import defaultdict
from functools import reduce

class Node:

    def __init__(self, name: str, is_accept: bool):
        self.name: str = name
        self.transitions: Dict[str, Set[Node]] = defaultdict(set)
        self.epsilon_transitions: Set[Node] = set()
        self.is_accept: bool = is_accept
        self.all_transitions: Dict[str, Set[Node]] = defaultdict(set)

    def transition_on(self, sym: str) -> Set['Node']:
        eps_trans: Set[Node] = self.eps_transitions(sym)
        my_trans: Set[Node] = set()
        if sym in self.transitions:
            my_trans = self.transitions[sym]
        return my_trans.union(eps_trans)

    def eps_transitions(self, sym: str) -> Set['Node']:
        return reduce(set.union,
                      [n.transition_on(sym) for n in self.epsilon_transitions],
                      set())
    
    def generate_all_transitions(self, alphabet: str) -> None:
        for sym in alphabet:
            self.all_transitions[sym].add(self.transition_on(sym))
    
    def add_edge(self, n: 'Node', sym: str) -> None:
        self.transitions[sym].add(n)

    def add_epsilon_edge(self, n: 'Node') -> None:
        self.epsilon_transitions.add(n)

    def __repr__(self) -> str:
        return self.name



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
                next_states = next_states.union(n.transition_on(chr))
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


    # Let our simple CFG be:
    # OneOrMore ::= '(' Val ')+'
    # ValExpr ::= [a-z0-9A-Z]+
    @staticmethod
    def from_pattern(pattern: str) -> 'NFA':
        input: List[str] = list(pattern)
        nodes: List[Node] = NFA.one_or_more(input)
        return NFA(set(nodes), nodes[0], "".join(set(input)))
    
    @staticmethod
    def one_or_more(input: str) -> Tuple[str]:
        if NFA.lookahead(input) != "(":
            raise ValueError("Expected opening parenthesis.")
        NFA.consume(input)
        nodes: List[Node] = NFA.val_expr(input)
        if NFA.lookahead(input, 2) != ")+":
            raise ValueError(f"Expected closing parenthesis and plus sign. Got {input}")
        nodes[-1].add_epsilon_edge(nodes[0])
        NFA.consume(input, 2)
        if input:
            raise ValueError(f"Input pattern has extra characters: {input}")
        return nodes
    
    @staticmethod
    def val_expr(input: List[str]) -> List[Node]:
        regex: str = r"[a-zA-Z0-9]+"
        match: Match = re.search(regex, "".join(input))
        if not match:
            raise ValueError(f"Expected {regex} in {''.join(input)}")
        sig: str = match.group(0)
        nodes: List[Node] = NFA.handle_sig(sig)
        NFA.consume(input, len(sig))
        return nodes
    
    @staticmethod
    def handle_sig(sig: str) -> List[Node]:
        start: Node = Node("q0", False)
        nodes: List[Node] = [start]
        curr: Node = start
        for i, chr in enumerate(sig, start=1):
            n: Node = Node(f"q{i}", False)
            nodes.append(n)
            curr.add_edge(n, chr)
            curr = n
        curr.is_accept = True
        return nodes


    @staticmethod
    def consume(input: List[str], count: int = 1) -> None:
        size = len(input)
        if size == count:
            input.clear()
        elif size < count:
            raise ValueError("Invalid input. Ran out of characters when attempting to parse.")
        del input[:count]
    
    @staticmethod
    def lookahead(input: List[str], count: int = 1) -> str:
        if len(input) >= count:
            return "".join(input[:count])
        else:
            raise ValueError("Attempted to lookahead past the length of the input.")
