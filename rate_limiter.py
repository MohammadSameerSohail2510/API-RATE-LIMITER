"""
A simple rate limiter implementation using a sliding window approach.
Tracks timestamps of requests in a list and removes old ones outside the window.
"""

import time
from collections import deque


class RateLimiter:
    def __init__(self, max_requests, window_seconds):
        """
        Initialize the rate limiter.
        
        max_requests: how many requests allowed in the time window
        window_seconds: the time window in seconds
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = deque()  # will store timestamps of requests

    def is_allowed(self):
        """
        Check if a new request is allowed.
        
        Returns True if allowed, False if rate limit exceeded.
        """
        current_time = time.time()
        
        # Remove old requests outside the window
        while self.requests and self.requests[0] < current_time - self.window_seconds:
            self.requests.popleft()
        
        # Check if we can add a new request
        if len(self.requests) < self.max_requests:
            self.requests.append(current_time)
            return True
        else:
            return False

    def get_remaining_requests(self):
        """
        Get how many more requests are allowed in the current window.
        """
        current_time = time.time()
        
        # Clean up old requests
        while self.requests and self.requests[0] < current_time - self.window_seconds:
            self.requests.popleft()
        
        return self.max_requests - len(self.requests)