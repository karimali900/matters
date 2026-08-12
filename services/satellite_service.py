def get_latest_satellite_meta(
    lat,
    lon
):

    return {

        "signal": 96,

        "sensor": "Sentinel-2",

        "capture": "2026-05-21",

        "cloud": "4%"
    }


def get_maritime_intel():

    return [
        {
            "count": 42,
            "name": "Suez Canal",
            "status": "Fluid"
        },
        {
            "count": 17,
            "name": "Strait of Hormuz",
            "status": "High Alert"
        },
        {
            "count": 10,
            "name": "Bab el-Mandeb",
            "status": "Escorted"
        }
    ]
