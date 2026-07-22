"""Reusable rate limiter.

Responsibility:
    Token-bucket / minimum-interval throttle shared by all sources so every API
    is rate-limited by construction (nba_api in particular is rate-sensitive).
"""

import time
from collections import deque



class RateLimiter:
    "class RateLimiter to limit the number of requests to the API"
    def __init__(self, min_interval_seconds: float, max_requests_per_minute: int, clock = time.monotonic):
        self.min_interval_seconds = min_interval_seconds
        self.max_requests_per_minute = max_requests_per_minute
        self.clock = clock
        self.window_length = 60 
        self.last_request_time = 0
        self.request_times = deque()

    def acquire(self):
        
        now = self.clock()
        "Step 1: spacing between requests"
        elapsed = now - self.last_request_time
        if elapsed < self.min_interval_seconds:
            time.sleep(self.min_interval_seconds - elapsed)
            now = self.clock()

        "Step 2: removing requests that are older than the window length"
        self._evict_old(now)
        
        if len(self.request_times) >= self.max_requests_per_minute:
            wait = self.request_times[0] + self.window_length - now
            if wait > 0:
                time.sleep(wait)
                now = self.clock()
                self._evict_old(now)

        "step 3: adding the current call"
        self.request_times.append(now)
        self.last_request_time = now


    def _evict_old(self, now):
        while self.request_times and self.request_times[0] <= now - self.window_length:
            self.request_times.popleft()


