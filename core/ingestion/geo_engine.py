```python
import re

class GeoEngine:

    def __init__(self):

        self.locations = {

            "gaza": (31.5017, 34.4668),
            "israel": (31.0461, 34.8516),
            "iran": (32.4279, 53.6880),
            "egypt": (26.8206, 30.8025),
            "ukraine": (48.3794, 31.1656),
            "russia": (61.5240, 105.3188),
            "red sea": (20.0, 38.0),
            "china": (35.8617, 104.1954),
            "taiwan": (23.6978, 120.9605)
        }

    # --------------------------------------------------
    # EXTRACT GEO
    # --------------------------------------------------
    def detect(self, text: str):

        lowered = text.lower()

        for place, coords in self.locations.items():

            if place in lowered:

                return {
                    "location": place,
                    "latitude": coords[0],
                    "longitude": coords[1]
                }

        return {
            "location": "unknown",
            "latitude": None,
            "longitude": None
        }


geo_engine = GeoEngine()
```
