#!/usr/bin/env python3
"""
Simple simulator to demonstrate the rate limiter in action.
Simulates a bunch of requests and shows which ones are allowed or denied.
"""

import time
import random
from rate_limiter import RateLimiter


def simulate_requests(limiter, num_requests, min_delay=0.1, max_delay=1.0):
    """
    Simulate a series of requests with random delays between them.
    
    limiter: the RateLimiter instance
    num_requests: how many requests to simulate
    min_delay/max_delay: random delay range between requests
    """
    allowed_count = 0
    denied_count = 0
    
    print(f"Simulating {num_requests} requests...")
    print(f"Rate limit: {limiter.max_requests} requests per {limiter.window_seconds} seconds")
    print("-" * 50)
    
    for i in range(num_requests):
        # Random delay to simulate real usage
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
        
        if limiter.is_allowed():
            allowed_count += 1
            status = "ALLOWED"
        else:
            denied_count += 1
            status = "DENIED "
        
        remaining = limiter.get_remaining_requests()
        print(f"Request {i+1:2d}: {status} | Remaining: {remaining}")
    
    print("-" * 50)
    print(f"Total: {allowed_count} allowed, {denied_count} denied")


def main():
    """
    Main function to run the simulation.
    """
    # Create a rate limiter: 5 requests per 10 seconds
    limiter = RateLimiter(max_requests=5, window_seconds=10)
    
    # Simulate 20 requests
    simulate_requests(limiter, num_requests=20)


if __name__ == "__main__":
    main()