from core.bus.event_bus import consume_event
import time
time.sleep(1)

def intelligence_consumer():

    print("🧠 Intelligence Consumer Started")

    while True:

        event = consume_event()

        try:
            process_event(event)

        except Exception as e:
            print("❌ Intelligence error:", e)
