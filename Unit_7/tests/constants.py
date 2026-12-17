BASE_URL = "https://petstore.swagger.io/v2"
BEARER_URL = "https://httpbin.org/bearer"

ALLOW_METHODS_HEADER = "Access-Control-Allow-Methods"


class Endpoints:
    PET = "/pet"
    PET_BY_ID = "/pet/{id}"


# Test Case 5 (bearer auth against httpbin.org) is written from scratch -
# add the httpbin.org base URL/endpoint yourself as part of that test.
