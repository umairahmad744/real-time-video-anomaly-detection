"""
Handles video ingestion and frame sampling.
"""

class VideoReader:
    def __init__(self, source, frame_rate):
        self.source = source
        self.frame_rate = frame_rate

    def read(self):
        """
        Generator that yields frames at specified sampling rate.
        """
        pass