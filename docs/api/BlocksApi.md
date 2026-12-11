# linkyhub_api.BlocksApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**blocks_audience**](BlocksApi.md#blocks_audience) | **PUT** /blocks/{blockId}/audience | Show a block only to some countries or devices. Empty lists show it to everyone.
[**blocks_connect_chat**](BlocksApi.md#blocks_connect_chat) | **POST** /blocks/{blockId}/chat | Turn on a CHAT block by setting up the creator’s live chat. Replies are read in the Linky Hub dashboard.
[**blocks_create**](BlocksApi.md#blocks_create) | **POST** /pages/{pageId}/blocks | Add a block to a page, after another block or at the end. Visible as soon as the page is published.
[**blocks_delete**](BlocksApi.md#blocks_delete) | **DELETE** /blocks/{blockId} | Remove a block. A product block takes its product with it.
[**blocks_duplicate**](BlocksApi.md#blocks_duplicate) | **POST** /blocks/{blockId}/duplicate | Copy a block, placing the copy straight after it.
[**blocks_move**](BlocksApi.md#blocks_move) | **POST** /blocks/{blockId}/move | Move a block between two others. Positions are computed here; never send one.
[**blocks_password**](BlocksApi.md#blocks_password) | **PUT** /blocks/{blockId}/password | Put a password on a link block, or null to remove it.
[**blocks_style**](BlocksApi.md#blocks_style) | **PUT** /blocks/{blockId}/style | Override one block’s look, for any block type: text, background, button, accent and border colours, radius, padding, font and an animation preset; device shows it on mobile or desktop only; responsive holds per-device settings overrides (e.g. { desktop: { layout: \&quot;grid2\&quot; } }) checked against the block’s schema. null clears it.
[**blocks_types**](BlocksApi.md#blocks_types) | **GET** /block-types | Every block type: what it is for, whether it needs Pro, whether a page can hold more than one, its settings as JSON Schema (with defaults) and the editor fields that set them.
[**blocks_update**](BlocksApi.md#blocks_update) | **PATCH** /blocks/{blockId} | Change a block’s settings, hide or show it, or schedule when it is visible.


# **blocks_audience**
> object blocks_audience(block_id, blocks_audience_request, idempotency_key=idempotency_key)

Show a block only to some countries or devices. Empty lists show it to everyone.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.blocks_audience_request import BlocksAudienceRequest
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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    blocks_audience_request = linkyhub_api.BlocksAudienceRequest() # BlocksAudienceRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Show a block only to some countries or devices. Empty lists show it to everyone.
        api_response = api_instance.blocks_audience(block_id, blocks_audience_request, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_audience:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_audience: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
 **blocks_audience_request** | [**BlocksAudienceRequest**](BlocksAudienceRequest.md)|  | 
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

# **blocks_connect_chat**
> object blocks_connect_chat(block_id, idempotency_key=idempotency_key)

Turn on a CHAT block by setting up the creator’s live chat. Replies are read in the Linky Hub dashboard.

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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Turn on a CHAT block by setting up the creator’s live chat. Replies are read in the Linky Hub dashboard.
        api_response = api_instance.blocks_connect_chat(block_id, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_connect_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_connect_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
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

# **blocks_create**
> object blocks_create(page_id, blocks_create_request, idempotency_key=idempotency_key)

Add a block to a page, after another block or at the end. Visible as soon as the page is published.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.blocks_create_request import BlocksCreateRequest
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
    api_instance = linkyhub_api.BlocksApi(api_client)
    page_id = 'page_id_example' # str | 
    blocks_create_request = linkyhub_api.BlocksCreateRequest() # BlocksCreateRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Add a block to a page, after another block or at the end. Visible as soon as the page is published.
        api_response = api_instance.blocks_create(page_id, blocks_create_request, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_id** | **str**|  | 
 **blocks_create_request** | [**BlocksCreateRequest**](BlocksCreateRequest.md)|  | 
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
**201** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **blocks_delete**
> object blocks_delete(block_id, idempotency_key=idempotency_key)

Remove a block. A product block takes its product with it.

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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Remove a block. A product block takes its product with it.
        api_response = api_instance.blocks_delete(block_id, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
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

# **blocks_duplicate**
> object blocks_duplicate(block_id, idempotency_key=idempotency_key)

Copy a block, placing the copy straight after it.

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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Copy a block, placing the copy straight after it.
        api_response = api_instance.blocks_duplicate(block_id, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_duplicate:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_duplicate: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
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

# **blocks_move**
> object blocks_move(block_id, blocks_move_request, idempotency_key=idempotency_key)

Move a block between two others. Positions are computed here; never send one.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.blocks_move_request import BlocksMoveRequest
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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    blocks_move_request = linkyhub_api.BlocksMoveRequest() # BlocksMoveRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Move a block between two others. Positions are computed here; never send one.
        api_response = api_instance.blocks_move(block_id, blocks_move_request, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_move:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_move: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
 **blocks_move_request** | [**BlocksMoveRequest**](BlocksMoveRequest.md)|  | 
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

# **blocks_password**
> object blocks_password(block_id, blocks_password_request, idempotency_key=idempotency_key)

Put a password on a link block, or null to remove it.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.blocks_password_request import BlocksPasswordRequest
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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    blocks_password_request = linkyhub_api.BlocksPasswordRequest() # BlocksPasswordRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Put a password on a link block, or null to remove it.
        api_response = api_instance.blocks_password(block_id, blocks_password_request, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_password:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_password: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
 **blocks_password_request** | [**BlocksPasswordRequest**](BlocksPasswordRequest.md)|  | 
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

# **blocks_style**
> object blocks_style(block_id, blocks_style_request, idempotency_key=idempotency_key)

Override one block’s look, for any block type: text, background, button, accent and border colours, radius, padding, font and an animation preset; device shows it on mobile or desktop only; responsive holds per-device settings overrides (e.g. { desktop: { layout: \"grid2\" } }) checked against the block’s schema. null clears it.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.blocks_style_request import BlocksStyleRequest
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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    blocks_style_request = linkyhub_api.BlocksStyleRequest() # BlocksStyleRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Override one block’s look, for any block type: text, background, button, accent and border colours, radius, padding, font and an animation preset; device shows it on mobile or desktop only; responsive holds per-device settings overrides (e.g. { desktop: { layout: \"grid2\" } }) checked against the block’s schema. null clears it.
        api_response = api_instance.blocks_style(block_id, blocks_style_request, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_style:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_style: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
 **blocks_style_request** | [**BlocksStyleRequest**](BlocksStyleRequest.md)|  | 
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

# **blocks_types**
> object blocks_types()

Every block type: what it is for, whether it needs Pro, whether a page can hold more than one, its settings as JSON Schema (with defaults) and the editor fields that set them.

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
    api_instance = linkyhub_api.BlocksApi(api_client)

    try:
        # Every block type: what it is for, whether it needs Pro, whether a page can hold more than one, its settings as JSON Schema (with defaults) and the editor fields that set them.
        api_response = api_instance.blocks_types()
        print("The response of BlocksApi->blocks_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_types: %s\n" % e)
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

# **blocks_update**
> object blocks_update(block_id, blocks_update_request, idempotency_key=idempotency_key)

Change a block’s settings, hide or show it, or schedule when it is visible.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.blocks_update_request import BlocksUpdateRequest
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
    api_instance = linkyhub_api.BlocksApi(api_client)
    block_id = 'block_id_example' # str | 
    blocks_update_request = linkyhub_api.BlocksUpdateRequest() # BlocksUpdateRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Change a block’s settings, hide or show it, or schedule when it is visible.
        api_response = api_instance.blocks_update(block_id, blocks_update_request, idempotency_key=idempotency_key)
        print("The response of BlocksApi->blocks_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlocksApi->blocks_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **block_id** | **str**|  | 
 **blocks_update_request** | [**BlocksUpdateRequest**](BlocksUpdateRequest.md)|  | 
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

