# VoiceGuard AI — Performance Benchmark

## Test Configuration

- Total requests: 1,000
- Concurrent workers: 20
- Test environment: Local Windows development machine
- API endpoint: `/audit`

## Measured Results

| Metric | Result |
|---|---:|
| Successful requests | 1,000 |
| Failed requests | 0 |
| Success rate | 100% |
| Total execution time | 12.705 seconds |
| Average latency | 0.2506 seconds |
| Median latency | 0.0907 seconds |
| P95 latency | 1.2355 seconds |
| Throughput | 78.71 requests/second |

## Interpretation

The prototype successfully processed all 1,000 requests in this test run. The measured throughput was 78.71 requests per second.

The results are specific to the local test environment and workload. They do not establish production-scale capacity.

## Limitations

Further testing is required with larger workloads, different transcript lengths, burst traffic, and production-like infrastructure before making claims about handling 100,000 daily calls.