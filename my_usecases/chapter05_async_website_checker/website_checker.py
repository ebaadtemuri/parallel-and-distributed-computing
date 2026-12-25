
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

import aiohttp


# Use the same websites for all three approaches.
URLS = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.microsoft.com",
]

TIMEOUT = 10
MAX_WORKERS = 5


# --------------------------------------------------
# Common function for sequential and threaded checks
# --------------------------------------------------

def check_website(url):
    """Check a website using Python's urllib library."""
    start = time.perf_counter()

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(request, timeout=TIMEOUT) as response:
            status = response.status
            response.read(1024)

        result = f"HTTP {status}"

    except HTTPError as error:
        result = f"HTTP {error.code}"

    except (URLError, TimeoutError, OSError) as error:
        result = f"Error: {error}"

    elapsed = time.perf_counter() - start

    return url, result, elapsed


# --------------------------------------------------
# Approach 1: Sequential execution
# --------------------------------------------------

def run_sequential():
    print("\n=== Sequential Execution ===")

    start = time.perf_counter()

    for url in URLS:
        url, result, elapsed = check_website(url)
        print(f"{url:<35} {result:<20} {elapsed:.3f}s")

    return time.perf_counter() - start


# --------------------------------------------------
# Approach 2: ThreadPoolExecutor
# --------------------------------------------------

def run_threaded():
    print("\n=== ThreadPoolExecutor ===")

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        results = executor.map(check_website, URLS)

        for url, result, elapsed in results:
            print(f"{url:<35} {result:<20} {elapsed:.3f}s")

    return time.perf_counter() - start


# --------------------------------------------------
# Approach 3: Asynchronous execution using asyncio
# --------------------------------------------------

async def check_website_async(session, url, semaphore):
    """Check one website asynchronously."""

    async with semaphore:
        start = time.perf_counter()

        try:
            async with session.get(url) as response:
                status = response.status
                await response.content.read(1024)

            result = f"HTTP {status}"

        except (aiohttp.ClientError, asyncio.TimeoutError) as error:
            result = f"Error: {error}"

        elapsed = time.perf_counter() - start

        return url, result, elapsed


async def run_async():
    print("\n=== Asyncio Execution ===")

    start = time.perf_counter()

    timeout = aiohttp.ClientTimeout(total=TIMEOUT)
    semaphore = asyncio.Semaphore(MAX_WORKERS)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [
            asyncio.create_task(
                check_website_async(session, url, semaphore)
            )
            for url in URLS
        ]

        results = await asyncio.gather(*tasks)

        for url, result, elapsed in results:
            print(f"{url:<35} {result:<20} {elapsed:.3f}s")

    return time.perf_counter() - start


# --------------------------------------------------
# Main program
# --------------------------------------------------

def main():
    sequential_time = run_sequential()
    threaded_time = run_threaded()
    asynchronous_time = asyncio.run(run_async())

    print("\n=== Performance Comparison ===")
    print(f"Sequential:  {sequential_time:.3f} seconds")
    print(f"Threaded:    {threaded_time:.3f} seconds")
    print(f"Asyncio:     {asynchronous_time:.3f} seconds")


if __name__ == "__main__":
    main()
