
# VoiceGuard AI — Performance Benchmark

## 1. Local Processing Benchmark

Test file: benchmark.py

- Number of runs: 100
- Average latency: 0.998 ms
- Median latency: 0.990 ms
- Minimum latency: 0.948 ms
- Maximum latency: 1.129 ms
- P95 latency: 1.060 ms

## 2. API Concurrency Benchmark

Test file: load_test.py

- Total requests: 100
- Concurrent workers: 10
- Successful requests: 100
- Failed requests: 0
- Total duration: 1.034 seconds
- Throughput: 96.74 requests/second
- Average latency: 97.99 ms
- Median latency: 68.01 ms
- P95 latency: 310.16 ms

## 3. Test Environment

- Operating system: Windows
- Python: 3.12
- API framework: FastAPI
- Database: SQLite
- Server: Uvicorn
- Benchmark target: Localhost

## 4. Observations

The hybrid audit function completed 100 sequential
runs with approximately 1 ms average processing
latency in the local test environment.

The API handled 100 requests using 10 concurrent
workers with zero failures in the recorded run.

An earlier run experienced connection interruptions.
Investigation identified Uvicorn automatic reload
during file changes as the cause. Disabling automatic
reload produced the successful run.

## 5. Limitations

These are local prototype measurements, not
production capacity guarantees.

The tests do not establish performance at 100,000
daily calls or under sustained production traffic.

Further evaluation should include:
- Larger request volumes
- Sustained load
- Higher concurrency
- Database contention
- Memory and CPU utilization
- Multiple server workers
- Production deployment conditions
