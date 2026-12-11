# linkyhub_api.ImportApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**import_apply**](ImportApi.md#import_apply) | **POST** /import | Add reviewed links to the page as link blocks; replaceExisting first deletes every link block.
[**import_preview**](ImportApi.md#import_preview) | **POST** /import/preview | Read the links off a public Linktree, Beacons or bio.link page. Writes nothing.


# **import_apply**
> object import_apply(import_apply_request, idempotency_key=idempotency_key)

Add reviewed links to the page as link blocks; replaceExisting first deletes every link block.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.import_apply_request import ImportApplyRequest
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
    api_instance = linkyhub_api.ImportApi(api_client)
    import_apply_request = linkyhub_api.ImportApplyRequest() # ImportApplyRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Add reviewed links to the page as link blocks; replaceExisting first deletes every link block.
        api_response = api_instance.import_apply(import_apply_request, idempotency_key=idempotency_key)
        print("The response of ImportApi->import_apply:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->import_apply: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **import_apply_request** | [**ImportApplyRequest**](ImportApplyRequest.md)|  | 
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

# **import_preview**
> object import_preview(import_preview_request, idempotency_key=idempotency_key)

Read the links off a public Linktree, Beacons or bio.link page. Writes nothing.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.import_preview_request import ImportPreviewRequest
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
    api_instance = linkyhub_api.ImportApi(api_client)
    import_preview_request = linkyhub_api.ImportPreviewRequest() # ImportPreviewRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Read the links off a public Linktree, Beacons or bio.link page. Writes nothing.
        api_response = api_instance.import_preview(import_preview_request, idempotency_key=idempotency_key)
        print("The response of ImportApi->import_preview:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->import_preview: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **import_preview_request** | [**ImportPreviewRequest**](ImportPreviewRequest.md)|  | 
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

