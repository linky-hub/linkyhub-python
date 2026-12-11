# linkyhub_api.PixelsApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**pixels_delete**](PixelsApi.md#pixels_delete) | **DELETE** /pixels/{provider} | Remove a provider’s pixel from the page.
[**pixels_list**](PixelsApi.md#pixels_list) | **GET** /pixels | Tracking pixels on the main page, and the providers that can be added.
[**pixels_set**](PixelsApi.md#pixels_set) | **PUT** /pixels/{provider} | Add or change a provider’s pixel id (paid plans). An empty id removes it.


# **pixels_delete**
> object pixels_delete(provider, idempotency_key=idempotency_key)

Remove a provider’s pixel from the page.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: personalKey
configuration = linkyhub_api.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.PixelsApi(api_client)
    provider = 'provider_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Remove a provider’s pixel from the page.
        api_response = api_instance.pixels_delete(provider, idempotency_key=idempotency_key)
        print("The response of PixelsApi->pixels_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PixelsApi->pixels_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 
 **idempotency_key** | **str**| A unique key per action (a UUID). A retry with the same key returns the first response (header &#x60;idempotent-replayed: true&#x60;) instead of running again; with a different request, a 409. Kept 24 hours. | [optional] 

### Return type

**object**

### Authorization

[personalKey](../README.md#personalKey), [atlas](../README.md#atlas)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **pixels_list**
> PagesList200Response pixels_list()

Tracking pixels on the main page, and the providers that can be added.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.pages_list200_response import PagesList200Response
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: personalKey
configuration = linkyhub_api.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.PixelsApi(api_client)

    try:
        # Tracking pixels on the main page, and the providers that can be added.
        api_response = api_instance.pixels_list()
        print("The response of PixelsApi->pixels_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PixelsApi->pixels_list: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**PagesList200Response**](PagesList200Response.md)

### Authorization

[personalKey](../README.md#personalKey), [atlas](../README.md#atlas)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **pixels_set**
> object pixels_set(provider, pixels_set_request, idempotency_key=idempotency_key)

Add or change a provider’s pixel id (paid plans). An empty id removes it.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.pixels_set_request import PixelsSetRequest
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: personalKey
configuration = linkyhub_api.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.PixelsApi(api_client)
    provider = 'provider_example' # str | 
    pixels_set_request = linkyhub_api.PixelsSetRequest() # PixelsSetRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Add or change a provider’s pixel id (paid plans). An empty id removes it.
        api_response = api_instance.pixels_set(provider, pixels_set_request, idempotency_key=idempotency_key)
        print("The response of PixelsApi->pixels_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PixelsApi->pixels_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider** | **str**|  | 
 **pixels_set_request** | [**PixelsSetRequest**](PixelsSetRequest.md)|  | 
 **idempotency_key** | **str**| A unique key per action (a UUID). A retry with the same key returns the first response (header &#x60;idempotent-replayed: true&#x60;) instead of running again; with a different request, a 409. Kept 24 hours. | [optional] 

### Return type

**object**

### Authorization

[personalKey](../README.md#personalKey), [atlas](../README.md#atlas)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

