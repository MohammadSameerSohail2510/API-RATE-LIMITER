# Rate Limiter Simulator

I built this project to understand how rate limiting works in software systems. Rate limiting is a way to control how many actions something can do in a given time period, which is useful for preventing abuse in things like web APIs.

## How it works

The core idea is a sliding window of time. We keep track of when each request happened using timestamps in a list. When checking if a new request is allowed, we first remove any old timestamps that are outside our time window. Then we see if we have room for one more request.

The `RateLimiter` class handles this logic. It uses a deque (double-ended queue) to efficiently add and remove timestamps. The `is_allowed()` method checks and potentially adds a new timestamp, while `get_remaining_requests()` tells you how many more are allowed right now.

The simulator script runs a bunch of fake requests with random delays between them, showing which ones get through and which get blocked. This helps visualize how the rate limiter behaves over time.

## Requirements

- Python 3.x (uses only standard library)

To run it, just do `python simulator.py` and watch the output.