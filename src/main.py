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
    level=INFO,
)
LOG: Logger = getLogger(f"src.{__name__}")

class SignalAnalyzer:

    def __init__(self, sig1: str, sig2: str):
        self.sig1: str = sig1
        self.sig2: str = sig2
        self.nfa1: NFA = NFABuilder(sig1).build()
        self.nfa2: NFA = NFABuilder(sig2).build()
        self.nfa_interleaved: NFA = NFAInterleaver(self.nfa1, self.nfa2).build()


    def analyze_sig(self, sig: str) -> bool:
        return self.nfa_interleaved.evaluate(sig)
    
def run_examples(save: bool) -> None:
    ship1: str = "(101)+"
    s2_alternatives: List[str] = ["(0)+", "(10)+", "(01)+", "(1)+", "(111)+"]
    signal: str = "100010101"
    outputs = []
    detectors = []
    for ship2 in s2_alternatives:
        sig_detector = SignalAnalyzer(ship1, ship2)
        detectors.append(sig_detector)
        outputs.append(sig_detector.analyze_sig(signal))
    handle_results(signal, detectors, outputs, save)

def asymptotic_analysis(debug: bool) -> None:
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

    c1 = 8 if debug else 1
    c2 = 3 if debug else 0.25
    plt.plot(n, t_us, label='SigInterleaving', color='red', linestyle='-')
    plt.plot(n, n_times_state_count(n, state_count, c1),
             label=f'{c1}*n*|states|', color='black', linestyle='--')
    plt.plot(n, n_times_state_count(n, state_count, c2),
             label=f'{c2}*n*|states|', color='black', linestyle='--')
    plt.xlabel('n')
    plt.ylabel('time (microseconds)')
    plt.title(f'|sig1|={len(ship1)-3} |sig2|={len(ship2)-3} Signal Interleaving Time Complexity')
    plt.legend()
    timestamp: str = datetime.now().strftime("%m-%d_%H-%M")
    plt.savefig(str(SAVE_DIR / f"asymp_analysis_{timestamp}.png"))


def n_times_state_count(x: List[float], state_count: int, c: float = 1.0) -> List[float]:
    return [c * i * state_count for i in x]

def handle_results(signal: str, detectors: List[SignalAnalyzer],
                   results: List[bool], save: bool) -> None:
    data: str = ""
    for d, r in zip(detectors, results):
        out_msg: str = f"{signal} is {'' if r else 'NOT '}an interleaving of {d.sig1} and {d.sig2}"
        data += f"----------\nInput:\n{signal}\n\nOutput:\n{out_msg}\n\n"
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
    run_examples(args.save)
    if args.asymptotic:
        asymptotic_analysis(args.debug)


if __name__ == "__main__":
    main(sys.argv)