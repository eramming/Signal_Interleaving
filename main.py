from typing import List
from datetime import datetime
from argparse import ArgumentParser, Namespace
import sys
from pathlib import Path
from NFA import NFA
from NFABuilder import NFABuilder


OUT_FILE: str = "results.txt"


class SignalAnalyzer:

    def __init__(self, sig1: str, sig2: str):
        self.sig1: str = sig1
        self.sig2: str = sig2
        self.nfa1: NFA = NFABuilder(sig1).build()
        self.nfa2: NFA = NFABuilder(sig2).build()
        # self.nfa_interleaved: NFA = NFA.interleave(self.nfa1, self.nfa2)


    def analyze_sig(self, sig: str) -> bool:
        return False


def handle_results(signal: str, sa: SignalAnalyzer, result: bool, save: bool) -> None:
    out_msg: str = f"{signal} is {'' if result else 'NOT '}an interleaving of {sa.sig1} and {sa.sig2}"
    data: str = f"Input:\n{signal}\n\nOutput:\n{out_msg}"
    if save:
        save_to_file(data)
    else:
        print(data)

def save_to_file(data: str) -> None:
    components: List[str] = OUT_FILE.split(".")
    timestamp: str = datetime.now().strftime("%m-%d_%H-%M")
    filename: str = f"{components[0]}_{timestamp}.{components[1]}"
    path = Path(__file__).parent / f"results/{filename}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data)

def parse_args(argv: List[str]) -> Namespace:
    parser: ArgumentParser = ArgumentParser(description="Script to test if a signal is an"
                                            "interleaving of 2 other signals.")
    parser.add_argument("--save", action="store_true", required=False, help="Save results to file.")
    return parser.parse_args(argv)


def main(argv: List[str]) -> None:
    args: Namespace = parse_args(argv[1:])
    ship1: str = "(101)+"
    ship2: str = "(0)+"
    signal: str = "100010101"
    sig_detector = SignalAnalyzer(ship1, ship2)

    example_in: str = "101101101101"
    print(f"Pattern: {ship1}\tInput: {example_in}\tDecision: {sig_detector.nfa1.evaluate(example_in)}")
    
    # output: bool = sig_detector.analyze_sig(signal)
    # handle_results(signal, sig_detector, output, args.save)


if __name__ == "__main__":
    main(sys.argv)