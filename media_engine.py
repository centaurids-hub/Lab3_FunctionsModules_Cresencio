# media_engine.py

CONTROL_NUM = 3 
FAVORITE_ARTIST = 'MALCOLM MILLER'
limit = CONTROL_NUM + len(FAVORITE_ARTIST)
def monitor(func):
    """Decorator to log processing status."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper

@monitor
def play_count_stream(limit):
    """Generator that yields squared even numbers up to the limit."""
    for i in range(limit + 1):
        if i % 2 == 0:
            yield i ** 2