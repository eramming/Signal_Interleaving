from typing import List, Set, Tuple
from NFA import NFA, Node
import re
from re import Match

class NFABuilder:

    def __init__(self):
        self.alphabet: Set[str] = None
        self.states: Set[Node] = None
        self.start: Node = None

    
    def build(self) -> NFA:
        return NFA(self.states, self.start, self.alphabet)


    # Let our simple CFG be:
    # OneOrMore ::= '(' Val ')+'
    # ValExpr ::= [a-z0-9A-Z]+
    def from_pattern(self, pattern: str) -> 'NFA':
        input: List[str] = list(pattern)
        nodes: List[Node] = NFA.one_or_more(input)
        for n in nodes:
        return NFA(set(nodes), nodes[0], "".join(set(input)))
    

    def one_or_more(self, input: str) -> Tuple[str]:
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
    
    def val_expr(self, input: List[str]) -> List[Node]:
        regex: str = r"[a-zA-Z0-9]+"
        match: Match = re.search(regex, "".join(input))
        if not match:
            raise ValueError(f"Expected {regex} in {''.join(input)}")
        sig: str = match.group(0)
        nodes: List[Node] = NFA.handle_sig(sig)
        NFA.consume(input, len(sig))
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