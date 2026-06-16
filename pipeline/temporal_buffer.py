"""
Maintains temporal window of tracked objects.
"""

class TemporalBuffer:
    def __init__(self, window_size):
        self.window_size = window_size

    def update(self, tracked_objects):
        """
        Stores historical object states.
        """
        pass