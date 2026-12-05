
import time
import statistics

from voiceguard.hybrid_engine import audit_conversation
from voiceguard.ml_engine import build_model


SAMPLE_TRANSCRIPT = """
Agent: Welcome to customer support.
Agent: I guarantee you will earn 20% returns.
Agent: Please send your OTP.
"""


def run_benchmark(number_of_runs=100):

    model = build_model()

    # Warm-up run: exclude model initialization
    audit_conversation(SAMPLE_TRANSCRIPT, model)

    timings = []

    for _ in range(number_of_runs):

        start = time.perf_counter()

        audit_conversation(SAMPLE_TRANSCRIPT, model)

        end = time.perf_counter()

        elapsed_ms = (end - start) * 1000

        timings.append(elapsed_ms)

    average = statistics.mean(timings)
    median = statistics.median(timings)
    minimum = min(timings)
    maximum = max(timings)

    sorted_timings = sorted(timings)

    p95_index = int(0.95 * (len(sorted_timings) - 1))
    p95 = sorted_timings[p95_index]

    print("\nVOICEGUARD AI - PERFORMANCE REPORT")
    print("=" * 40)

    print("Number of runs:", number_of_runs)

    print(f"Average latency: {average:.3f} ms")
    print(f"Median latency:  {median:.3f} ms")
    print(f"Minimum latency: {minimum:.3f} ms")
    print(f"Maximum latency: {maximum:.3f} ms")
    print(f"P95 latency:     {p95:.3f} ms")


if __name__ == "__main__":

    run_benchmark(100)
