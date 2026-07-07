"""
Sales Data Collector
Configuration File
"""

APP_NAME = "Sales Data Collector"

VERSION = "1.0.0"

DATA_FOLDER = "data"

LOG_FOLDER = "logs"

EXCEL_FOLDER = "data"

PDF_FOLDER = "data"

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

USER_AGENT = "SalesDataCollector/1.0"

ACTIVITIES = {

    "محطات الوقود": {
        "key": "amenity",
        "value": "fuel"
    },

    "سوبر ماركت": {
        "key": "shop",
        "value": "supermarket"
    },

    "بقالات": {
        "key": "shop",
        "value": "convenience"
    },

    "تموينات": {
        "key": "shop",
        "value": "convenience"
    }

}