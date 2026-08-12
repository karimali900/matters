from queue import Queue

# central intelligence queue
EVENT_BUS = Queue()


def publish_event(event: dict):
    """
    Push event into intelligence pipeline.
    """
    EVENT_BUS.put(event)


def consume_event():
    """
    Retrieve next event from queue.
    """
    return EVENT_BUS.get()
