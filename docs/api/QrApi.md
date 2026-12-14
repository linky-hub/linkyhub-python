# linkyhub_api.QrApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**qr_get**](QrApi.md#qr_get) | **GET** /qr | An SVG QR code pointing at the creator’s page, in their colours and optionally with their avatar.


# **qr_get**
> object qr_get(foreground=foreground, background=background, size=size, logo=logo, margin=margin, track=track, utm_medium=utm_medium, short_link_id=short_link_id)

An SVG QR code pointing at the creator’s page, in their colours and optionally with their avatar.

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
    api_instance = linkyhub_api.QrApi(api_client)
    foreground = 'foreground_example' # str |  (optional)
    background = 'background_example' # str |  (optional)
    size = 56 # int |  (optional)
    logo = True # bool |  (optional)
    margin = 56 # int |  (optional)
    track = True # bool |  (optional)
    utm_medium = 'utm_medium_example' # str |  (optional)
    short_link_id = 'short_link_id_example' # str |  (optional)

    try:
        # An SVG QR code pointing at the creator’s page, in their colours and optionally with their avatar.
        api_response = api_instance.qr_get(foreground=foreground, background=background, size=size, logo=logo, margin=margin, track=track, utm_medium=utm_medium, short_link_id=short_link_id)
        print("The response of QrApi->qr_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling QrApi->qr_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **foreground** | **str**|  | [optional] 
 **background** | **str**|  | [optional] 
 **size** | **int**|  | [optional] 
 **logo** | **bool**|  | [optional] 
 **margin** | **int**|  | [optional] 
 **track** | **bool**|  | [optional] 
 **utm_medium** | **str**|  | [optional] 
 **short_link_id** | **str**|  | [optional] 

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

