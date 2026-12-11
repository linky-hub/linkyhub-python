# linkyhub_api.PageSpecApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**page_spec_schema**](PageSpecApi.md#page_spec_schema) | **GET** /page-spec/schema | The page spec format (page-as-code) as JSON Schema: what pages.plan and pages.apply take and pages.export returns.


# **page_spec_schema**
> object page_spec_schema()

The page spec format (page-as-code) as JSON Schema: what pages.plan and pages.apply take and pages.export returns.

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
    api_instance = linkyhub_api.PageSpecApi(api_client)

    try:
        # The page spec format (page-as-code) as JSON Schema: what pages.plan and pages.apply take and pages.export returns.
        api_response = api_instance.page_spec_schema()
        print("The response of PageSpecApi->page_spec_schema:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PageSpecApi->page_spec_schema: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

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

