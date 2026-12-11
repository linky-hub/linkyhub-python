# linkyhub_api.TranslationsApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**translations_delete**](TranslationsApi.md#translations_delete) | **DELETE** /page/translations/{locale} | Delete a translation.
[**translations_get_block**](TranslationsApi.md#translations_get_block) | **GET** /page/translations/{locale}/blocks/{blockId} | One block’s override in one language, with the keys it may hold: text, media (URL/image swaps) and list items by index (e.g. FAQ items[i].question).
[**translations_list**](TranslationsApi.md#translations_list) | **GET** /page/translations | The main page’s language, its translations, which settings of each block are translatable, and the supported languages.
[**translations_save**](TranslationsApi.md#translations_save) | **PUT** /page/translations/{locale} | Create or change a translation. Only fields sent are changed; isPublished adds it to the language switcher.
[**translations_set_block**](TranslationsApi.md#translations_set_block) | **PUT** /page/translations/{locale}/blocks/{blockId} | Replace one block’s override in one language: translated text, swapped URLs/images (kept only if the block still validates), list items by index ({ items: [{ question, answer }] }), and _hidden: true to hide the block in that language. null removes it. Creates the translation unpublished if needed.
[**translations_set_default**](TranslationsApi.md#translations_set_default) | **PUT** /page/locale | Set the language the main page is written in.


# **translations_delete**
> object translations_delete(locale, idempotency_key=idempotency_key)

Delete a translation.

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
    api_instance = linkyhub_api.TranslationsApi(api_client)
    locale = 'locale_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Delete a translation.
        api_response = api_instance.translations_delete(locale, idempotency_key=idempotency_key)
        print("The response of TranslationsApi->translations_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranslationsApi->translations_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **locale** | **str**|  | 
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

# **translations_get_block**
> object translations_get_block(locale, block_id)

One block’s override in one language, with the keys it may hold: text, media (URL/image swaps) and list items by index (e.g. FAQ items[i].question).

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
    api_instance = linkyhub_api.TranslationsApi(api_client)
    locale = 'locale_example' # str | 
    block_id = 'block_id_example' # str | 

    try:
        # One block’s override in one language, with the keys it may hold: text, media (URL/image swaps) and list items by index (e.g. FAQ items[i].question).
        api_response = api_instance.translations_get_block(locale, block_id)
        print("The response of TranslationsApi->translations_get_block:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranslationsApi->translations_get_block: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **locale** | **str**|  | 
 **block_id** | **str**|  | 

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

# **translations_list**
> PagesList200Response translations_list()

The main page’s language, its translations, which settings of each block are translatable, and the supported languages.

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
    api_instance = linkyhub_api.TranslationsApi(api_client)

    try:
        # The main page’s language, its translations, which settings of each block are translatable, and the supported languages.
        api_response = api_instance.translations_list()
        print("The response of TranslationsApi->translations_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranslationsApi->translations_list: %s\n" % e)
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

# **translations_save**
> object translations_save(locale, translations_save_request, idempotency_key=idempotency_key)

Create or change a translation. Only fields sent are changed; isPublished adds it to the language switcher.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.translations_save_request import TranslationsSaveRequest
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
    api_instance = linkyhub_api.TranslationsApi(api_client)
    locale = 'locale_example' # str | 
    translations_save_request = linkyhub_api.TranslationsSaveRequest() # TranslationsSaveRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Create or change a translation. Only fields sent are changed; isPublished adds it to the language switcher.
        api_response = api_instance.translations_save(locale, translations_save_request, idempotency_key=idempotency_key)
        print("The response of TranslationsApi->translations_save:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranslationsApi->translations_save: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **locale** | **str**|  | 
 **translations_save_request** | [**TranslationsSaveRequest**](TranslationsSaveRequest.md)|  | 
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

# **translations_set_block**
> object translations_set_block(locale, block_id, translations_set_block_request, idempotency_key=idempotency_key)

Replace one block’s override in one language: translated text, swapped URLs/images (kept only if the block still validates), list items by index ({ items: [{ question, answer }] }), and _hidden: true to hide the block in that language. null removes it. Creates the translation unpublished if needed.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.translations_set_block_request import TranslationsSetBlockRequest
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
    api_instance = linkyhub_api.TranslationsApi(api_client)
    locale = 'locale_example' # str | 
    block_id = 'block_id_example' # str | 
    translations_set_block_request = linkyhub_api.TranslationsSetBlockRequest() # TranslationsSetBlockRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Replace one block’s override in one language: translated text, swapped URLs/images (kept only if the block still validates), list items by index ({ items: [{ question, answer }] }), and _hidden: true to hide the block in that language. null removes it. Creates the translation unpublished if needed.
        api_response = api_instance.translations_set_block(locale, block_id, translations_set_block_request, idempotency_key=idempotency_key)
        print("The response of TranslationsApi->translations_set_block:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranslationsApi->translations_set_block: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **locale** | **str**|  | 
 **block_id** | **str**|  | 
 **translations_set_block_request** | [**TranslationsSetBlockRequest**](TranslationsSetBlockRequest.md)|  | 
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

# **translations_set_default**
> object translations_set_default(translations_set_default_request, idempotency_key=idempotency_key)

Set the language the main page is written in.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.translations_set_default_request import TranslationsSetDefaultRequest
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
    api_instance = linkyhub_api.TranslationsApi(api_client)
    translations_set_default_request = linkyhub_api.TranslationsSetDefaultRequest() # TranslationsSetDefaultRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Set the language the main page is written in.
        api_response = api_instance.translations_set_default(translations_set_default_request, idempotency_key=idempotency_key)
        print("The response of TranslationsApi->translations_set_default:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranslationsApi->translations_set_default: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **translations_set_default_request** | [**TranslationsSetDefaultRequest**](TranslationsSetDefaultRequest.md)|  | 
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

