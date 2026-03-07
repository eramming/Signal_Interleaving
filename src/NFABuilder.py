from typing import List, Set, Tuple
from NFA import NFA, Node
import re
from re import Match
from functools import reduce


class NFABuilder:

    def __init__(self, pattern: str):
        self.pattern: str = pattern
        self.alphabet: Set[str] = None
        self.states: Set[Node] = None
        self.start: Node = None
        self.from_pattern(pattern)

    def build(self) -> NFA:
        build_cost = reduce(lambda acc, x: 1 + x.build_cost + acc, self.states, 0)
        return NFA(self.states, self.start, self.alphabet, build_cost)

    # Let our simple CFG be:
    # OneOrMore ::= '(' ValExpr ')+'
    # ValExpr ::= [a-z0-9A-Z]+
    def from_pattern(self, pattern: str) -> None:
        input: List[str] = list(pattern)
        nodes: List[Node] = self.one_or_more(input)
        for n in nodes:
            n.set_full_transitions(self.alphabet)
        self.states = set(nodes)
        self.start = nodes[0]

    def one_or_more(self, input: str) -> Tuple[str]:
        if self.lookahead(input) != "(":
            raise ValueError("Expected opening parenthesis.")
        self.consume(input)
        nodes: List[Node] = self.val_expr(input)
        if self.lookahead(input, 2) != ")+":
            raise ValueError(f"Expected closing parenthesis and plus sign. Got {input}")
        nodes[-1].add_edge(nodes[0], "")
        self.consume(input, 2)
        if input:
            raise ValueError(f"Input pattern has extra characters: {input}")
        return nodes
    
    def val_expr(self, input: List[str]) -> List[Node]:
        regex: str = r"[a-zA-Z0-9]+"
        match: Match = re.search(regex, "".join(input))
        if not match:
            raise ValueError(f"Expected {regex} in {''.join(input)}")
        sig: str = match.group(0)
        self.alphabet = set(sig)
        nodes: List[Node] = self.handle_sig(sig)
        self.consume(input, len(sig))
        return nodes
    
    def handle_sig(self, sig: str) -> List[Node]:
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


    def consume(self, input: List[str], count: int = 1) -> None:
        size = len(input)
        if size == count:
            input.clear()
        elif size < count:
            raise ValueError("Invalid input. Ran out of characters when attempting to parse.")
        del input[:count]
    

    def lookahead(self, input: List[str], count: int = 1) -> str:
        if len(input) >= count:
            return "".join(input[:count])
        else:
            raise ValueError("Attempted to lookahead past the length of the input.")