
# VoiceGuard AI - Load Test Results

## Test Environment
- API: FastAPI
- Load testing: Python requests
- Concurrent workers: 20
- Test date: 5 December 2026

## Test 1: 500 Requests
- Successful: 500
- Failed: 0
- Success rate: 100%
- Throughput: 96.6 requests/second
- Average latency: 0.2 seconds
- P95 latency: 0.8799 seconds

## Test 2: 1000 Requests
- Successful: 1000
- Failed: 0
- Success rate: 100%
- Throughput: 78.71 requests/second
- Average latency: 0.2506 seconds
- Median latency: 0.0907 seconds
- P95 latency: 1.2355 seconds

## Conclusion
Both local load tests completed without failed requests.
Throughput decreased and P95 latency increased in the
larger test. Further testing is needed to understand
performance limits and production scalability.


## Automated Test Results

- Test framework: pytest
- Total tests: 19
- Passed: 19
- Failed: 0
- Warnings: 1
- Execution time: 2.77 seconds

All 19 automated tests passed successfully.
One dependency deprecation warning was reported.
