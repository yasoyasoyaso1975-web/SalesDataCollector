import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"


TAGS = {
    "محطات الوقود": '["amenity"="fuel"]',
    "سوبر ماركت": '["shop"="supermarket"]',
    "بقالات": '["shop"="convenience"]',
    "تموينات": '["shop"="convenience"]'
}


def get_area_id(city, district):
    query = f"""
    [out:json];
    area["name"="{district}"]["boundary"="administrative"];
    out ids;
    """

    r = requests.get(
        OVERPASS_URL,
        params={"data": query},
        timeout=60
    )

    data = r.json()

    if len(data["elements"]) == 0:
        return None

    return data["elements"][0]["id"] + 3600000000


def collect(city, district, activity, callback):

    callback("البحث عن حدود الحي...",10)

    area = get_area_id(city,district)

    if area is None:
        callback("تعذر العثور على الحي",100)
        return []

    callback("جمع البيانات...",35)

    tag = TAGS[activity]

    query = f"""
    [out:json][timeout:120];

    (
      node
      {tag}
      (area:{area});

      way
      {tag}
      (area:{area});

      relation
      {tag}
      (area:{area});
    );

    out center tags;
    """

    r = requests.get(
        OVERPASS_URL,
        params={"data":query},
        timeout=120
    )

    data = r.json()

    results=[]

    callback("معالجة النتائج...",70)

    for item in data["elements"]:

        tags=item.get("tags",{})

        name=tags.get("name","")

        phone=tags.get("phone","")

        street=tags.get("addr:street","")

        city_name=tags.get("addr:city",city)

        lat=item.get("lat")

        lon=item.get("lon")

        if lat is None:

            center=item.get("center",{})

            lat=center.get("lat")

            lon=center.get("lon")

        results.append({

            "name":name,

            "phone":phone,

            "street":street,

            "city":city_name,

            "lat":lat,

            "lon":lon

        })

    callback(f"تم العثور على {len(results)} نتيجة",100)

    return results