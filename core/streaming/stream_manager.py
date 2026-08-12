class StreamManager:
    async def stream(self):

        events = [
            {"text": "Wheat prices rising in Egypt"},
            {"text": "Flood risk in Delta region"},
            {"text": "Fuel shortages reported"},
        ]

        for event in events:
            yield event
