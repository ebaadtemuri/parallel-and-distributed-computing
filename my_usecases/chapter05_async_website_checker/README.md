# Chapter 5 — Asynchronous Programming: Website Status Checker

## Overview

This project demonstrates different approaches to checking the availability of multiple websites using Python.

It compares three execution methods:

1. Sequential execution
2. Multithreading using `ThreadPoolExecutor`
3. Asynchronous execution using `asyncio` and `aiohttp`

The objective is to understand how concurrency can improve the execution of I/O-bound tasks, such as sending HTTP requests to multiple websites.

## Concepts Demonstrated

- Sequential execution
- Thread-based concurrency
- Asynchronous programming
- Coroutines using `async` and `await`
- Event loop using `asyncio.run()`
- Task creation using `asyncio.create_task()`
- Concurrent execution using `asyncio.gather()`
- Limiting concurrency using `asyncio.Semaphore`
- Measuring execution time using `time.perf_counter()`
- Handling network errors and HTTP responses

## Requirements

- Python 3.10 or later
- aiohttp

Install the dependency:

```bash
py -m pip install aiohttp
```

## Project Structure

```text
chapter05_async_website_checker/
├── website_checker.py
└── README.md
```

## How to Run

From the root directory of the repository, execute:

```bash
py my_usecases/chapter05_async_website_checker/website_checker.py
```

## Execution Methods

### 1. Sequential Execution

Checks each website one after another. The next request starts after the previous request finishes.

### 2. ThreadPoolExecutor

Uses multiple worker threads to check websites concurrently. This is useful for I/O-bound operations because threads can perform other work while waiting for network responses.

### 3. Asyncio

Uses asynchronous programming with `aiohttp`. Tasks are created and managed by the event loop, allowing multiple HTTP requests to make progress without requiring a separate thread for each request.

A semaphore limits the number of concurrent requests.

## Performance Comparison

The following measurements were recorded during one test run:

| Execution Method | Total Execution Time |
|---|---:|
| Sequential | 3.607 seconds |
| ThreadPoolExecutor | 0.831 seconds |
| Asyncio | 1.705 seconds |

### Observations

- Sequential execution took the longest because requests were processed one at a time.
- ThreadPoolExecutor achieved the shortest execution time in this test.
- Asyncio also reduced execution time compared with sequential execution.
- ThreadPoolExecutor was approximately 4.34 times faster than sequential execution in this particular run.

These results are not guaranteed to remain the same in every run. Website response times, network conditions, and server behavior can affect the measurements.

## Error Handling

The program handles network errors, timeouts, and HTTP responses without terminating the entire execution.

HTTP status codes can vary between test runs. For example, a website may return HTTP 200 in one run and HTTP 403 in another.

A previous test also encountered an SSL certificate verification error with GitHub. The program handled that error without crashing.

## Conclusion

This project demonstrates three approaches to performing multiple network requests in Python.

The results illustrate how multithreading and asynchronous programming can reduce execution time for I/O-bound operations compared with sequential execution.

The experiment also demonstrates that the fastest approach can vary depending on network conditions and the behavior of external servers.