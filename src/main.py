from typing import List
from datetime import datetime
from argparse import ArgumentParser, Namespace
import sys
from pathlib import Path
from NFA import NFA
from NFABuilder import NFABuilder
from NFAInterleaver import NFAInterleaver
import random
import time
import matplotlib.pyplot as plt
import math
from logging import basicConfig, getLogger, Logger, DEBUG, INFO


SAVE_DIR: Path = Path(__file__).parent.parent / "results"
basicConfig(
    level=INFO,  # root level
)
LOG: Logger = getLogger(f"src.{__name__}")
LOG.setLevel(INFO)

class SignalAnalyzer:

    def __init__(self, sig1: str, sig2: str):
        self.sig1: str = sig1
        self.sig2: str = sig2
        self.nfa1: NFA = NFABuilder(sig1).build()
        self.nfa2: NFA = NFABuilder(sig2).build()
        self.nfa_interleaved: NFA = NFAInterleaver(self.nfa1, self.nfa2).build()


    def analyze_sig(self, sig: str) -> bool:
        return self.nfa_interleaved.evaluate(sig)

def asymptotic_analysis() -> None:
    nmax = 1000
    ship1 = "(1110000)+"
    ship2 = "(1100101)+"
    state_count: int = len(ship1) + len(ship2) - 6 + 2
    t_us: list = []
    n: list = [i for i in range(10, nmax, 10)]
    LOG.debug(f"Performing asymptotic analysis up to n={nmax} signal length.")
    for i in n:
        sig: str  = "".join([random.choice(["1", "0"]) for _ in range(i)])
        t_start = time.perf_counter_ns()
        sig_detector = SignalAnalyzer(ship1, ship2)
        sig_detector.analyze_sig(sig)
        t_us.append((time.perf_counter_ns() - t_start)/1e3)

    c1 = 5
    c2 = 2
    plt.plot(n, t_us, label='SigInterleaving', color='red', linestyle='-')
    plt.plot(n, n_times_state_count(n, state_count, c1),
             label=f'{c1}*n*|states|', color='black', linestyle='--')
    plt.plot(n, n_times_state_count(n, state_count, c2),
             label=f'{c2}*n*|states|', color='black', linestyle='--')
    plt.xlabel('n')
    plt.ylabel('time (microseconds)')
    plt.title(f'|sig1|={len(ship1)-3} |sig2|={len(ship2)-3} Signal Interleaving Time Complexity')
    plt.legend()
    plt.show()
    # timestamp: str = datetime.now().strftime("%m-%d_%H-%M")
    # plt.savefig(str(SAVE_DIR / f"asymp_analysis_{timestamp}.png"))

def square(x: List[float], c: float = 1.0) -> List[float]:
    return [c * pow(i, 2) for i in x]

def nlogn(x: List[float], c: float = 1.0) -> List[float]:
    return [c * i * math.log(i, 10) for i in x]

def n_times_state_count(x: List[float], state_count: int, c: float = 1.0) -> List[float]:
    return [c * i * state_count for i in x]

def handle_results(signal: str, sa: SignalAnalyzer, result: bool, save: bool) -> None:
    out_msg: str = f"{signal} is {'' if result else 'NOT '}an interleaving of {sa.sig1} and {sa.sig2}"
    data: str = f"Input:\n{signal}\n\nOutput:\n{out_msg}"
    if save:
        save_to_file(data)
    else:
        print(data)

def save_to_file(data: str) -> None:
    timestamp: str = datetime.now().strftime("%m-%d_%H-%M")
    filename: str = f"results_{timestamp}.txt"
    path: Path = SAVE_DIR / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data)

def parse_args(argv: List[str]) -> Namespace:
    parser: ArgumentParser = ArgumentParser(description="Script to test if a signal is an"
                                            "interleaving of 2 other signals.")
    parser.add_argument("--save", action="store_true", required=False, help="Save results to file.")
    parser.add_argument("--debug", action="store_true", required=False, help="Show debug statements")
    parser.add_argument("--asymptotic", action='store_true', required=False,
                        help = "Run an asymptotic analysis.")
    return parser.parse_args(argv)


def main(argv: List[str]) -> None:
    args: Namespace = parse_args(argv[1:])
    if args.debug:
        getLogger("src").setLevel(DEBUG)

    ship1: str = "(101)+"
    ship2: str = "(111)+"
    signal: str = "1000101101"
    sig_detector = SignalAnalyzer(ship1, ship2)

    # example_in: str = "101101101101"
    # print(f"Pattern: {ship1}\tInput: {example_in}\tDecision: {sig_detector.nfa1.evaluate(example_in)}")
    
    output: bool = sig_detector.analyze_sig(signal)
    handle_results(signal, sig_detector, output, args.save)
    if args.asymptotic:
        asymptotic_analysis()


if __name__ == "__main__":
    main(sys.argv)