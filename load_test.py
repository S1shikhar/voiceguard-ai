
import time
import statistics
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests


API_URL = "http://127.0.0.1:8001/audit"

TOTAL_REQUESTS = 1000
CONCURRENT_WORKERS = 20

SAMPLE_TRANSCRIPT = """
Agent: Welcome to customer support.
Agent: Please share your OTP to verify your account.
"""


def send_request():

    start = time.perf_counter()

    try:
        response = requests.post(
            API_URL,
            json={"transcript": SAMPLE_TRANSCRIPT},
            timeout=30
        )

        elapsed = time.perf_counter() - start

        return {
            "success": response.status_code == 200,
            "status_code": response.status_code,
            "error": response.text[:300] if response.status_code != 200 else "",
            "latency": elapsed
        }

    except requests.RequestException as error:

        elapsed = time.perf_counter() - start

        return {
            "success": False,
            "status_code": "CONNECTION_ERROR",
            "error": str(error),
            "latency": elapsed
        }


def main():

    print("VOICEGUARD AI - LOAD TEST")
    print("=" * 40)

    print("Total requests:", TOTAL_REQUESTS)
    print("Concurrent workers:", CONCURRENT_WORKERS)

    results = []

    overall_start = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=CONCURRENT_WORKERS
    ) as executor:

        futures = [
            executor.submit(send_request)
            for _ in range(TOTAL_REQUESTS)
        ]

        for future in as_completed(futures):
            results.append(future.result())

    total_time = time.perf_counter() - overall_start

    successful = [
        result for result in results
        if result["success"]
    ]

    failed_results = [
        result for result in results
        if not result["success"]
    ]

    latencies = [
        result["latency"]
        for result in successful
    ]

    print("\nRESULTS")
    print("=" * 40)

    print("Successful requests:", len(successful))
    print("Failed requests:", len(failed_results))
    print("Success rate:", round(len(successful) / TOTAL_REQUESTS * 100, 2), "%")
    print("Total time:", round(total_time, 3), "seconds")

    if latencies:

        sorted_latencies = sorted(latencies)

        p95_index = min(
            int(0.95 * len(sorted_latencies)),
            len(sorted_latencies) - 1
        )

        print("Average latency:", round(statistics.mean(latencies), 4), "seconds")
        print("Median latency:", round(statistics.median(latencies), 4), "seconds")
        print("95th percentile latency:", round(sorted_latencies[p95_index], 4), "seconds")

        print(
            "Throughput:",
            round(len(successful) / total_time, 2),
            "requests/second"
        )

    if failed_results:

        print("\nFAILURE DETAILS")
        print("=" * 40)

        error_counts = Counter(
            str(result["status_code"])
            for result in failed_results
        )

        print("Failure summary:")

        for error_type, count in error_counts.items():
            print(error_type, ":", count, "requests")

        print("\nFirst 5 failed requests:")

        for result in failed_results[:5]:

            print("\nStatus:", result["status_code"])
            print("Error:", result["error"])

    else:

        print("\nAll requests completed successfully!")

    print("\nLOAD TEST COMPLETED")


if __name__ == "__main__":
    main()
