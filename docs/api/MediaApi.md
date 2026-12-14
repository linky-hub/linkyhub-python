# linkyhub_api.MediaApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**media_fonts**](MediaApi.md#media_fonts) | **POST** /media/fonts | Upload a custom font (Pro; multipart part \&quot;file\&quot;; WOFF2, WOFF, TTF or OTF, ≤2 MB; 10 font uploads an hour; rebuilt and stored as WOFF2). Use the url in theme.typography.customFonts.
[**media_upload**](MediaApi.md#media_upload) | **POST** /media | Upload an image or SVG icon (multipart, part \&quot;file\&quot;; images ≤8 MB, SVG ≤100 KB, sanitised) and get a URL for product images or block settings.
[**media_videos**](MediaApi.md#media_videos) | **POST** /media/videos | Upload a video (Pro) for a video background or block: multipart part \&quot;file\&quot;, or the raw bytes with Content-Type: video/mp4|video/webm|video/quicktime and options in the query (≤200 MB either way, streamed to disk; 10 video uploads an hour). MP4, MOV or WebM in; out comes a web-ready H.264 MP4 (faststart, longest side &#x60;width&#x60;, default 720) and a WebP poster. Optional start, duration (≤120 s), mute.


# **media_fonts**
> object media_fonts(file, idempotency_key=idempotency_key, family=family)

Upload a custom font (Pro; multipart part \"file\"; WOFF2, WOFF, TTF or OTF, ≤2 MB; 10 font uploads an hour; rebuilt and stored as WOFF2). Use the url in theme.typography.customFonts.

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
    api_instance = linkyhub_api.MediaApi(api_client)
    file = 'file_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)
    family = 'family_example' # str | Echoed back, for customFonts. (optional)

    try:
        # Upload a custom font (Pro; multipart part \"file\"; WOFF2, WOFF, TTF or OTF, ≤2 MB; 10 font uploads an hour; rebuilt and stored as WOFF2). Use the url in theme.typography.customFonts.
        api_response = api_instance.media_fonts(file, idempotency_key=idempotency_key, family=family)
        print("The response of MediaApi->media_fonts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_fonts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **str**|  | 
 **idempotency_key** | **str**| A unique key per action (a UUID). A retry with the same key returns the first response (header &#x60;idempotent-replayed: true&#x60;) instead of running again; with a different request, a 409. Kept 24 hours. | [optional] 
 **family** | **str**| Echoed back, for customFonts. | [optional] 

### Return type

**object**

### Authorization

[personalKey](../README.md#personalKey), [atlas](../README.md#atlas)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_upload**
> object media_upload(file, idempotency_key=idempotency_key)

Upload an image or SVG icon (multipart, part \"file\"; images ≤8 MB, SVG ≤100 KB, sanitised) and get a URL for product images or block settings.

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
    api_instance = linkyhub_api.MediaApi(api_client)
    file = 'file_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Upload an image or SVG icon (multipart, part \"file\"; images ≤8 MB, SVG ≤100 KB, sanitised) and get a URL for product images or block settings.
        api_response = api_instance.media_upload(file, idempotency_key=idempotency_key)
        print("The response of MediaApi->media_upload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_upload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **str**|  | 
 **idempotency_key** | **str**| A unique key per action (a UUID). A retry with the same key returns the first response (header &#x60;idempotent-replayed: true&#x60;) instead of running again; with a different request, a 409. Kept 24 hours. | [optional] 

### Return type

**object**

### Authorization

[personalKey](../README.md#personalKey), [atlas](../README.md#atlas)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **media_videos**
> object media_videos(file, idempotency_key=idempotency_key, width=width, start=start, duration=duration, mute=mute)

Upload a video (Pro) for a video background or block: multipart part \"file\", or the raw bytes with Content-Type: video/mp4|video/webm|video/quicktime and options in the query (≤200 MB either way, streamed to disk; 10 video uploads an hour). MP4, MOV or WebM in; out comes a web-ready H.264 MP4 (faststart, longest side `width`, default 720) and a WebP poster. Optional start, duration (≤120 s), mute.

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
    api_instance = linkyhub_api.MediaApi(api_client)
    file = 'file_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)
    width = 56 # int | Longest side of the output in px (default 720). (optional)
    start = 3.4 # float | Seconds to skip from the start. (optional)
    duration = 3.4 # float | Seconds to keep (max 120). (optional)
    mute = True # bool | Drop the audio track. (optional)

    try:
        # Upload a video (Pro) for a video background or block: multipart part \"file\", or the raw bytes with Content-Type: video/mp4|video/webm|video/quicktime and options in the query (≤200 MB either way, streamed to disk; 10 video uploads an hour). MP4, MOV or WebM in; out comes a web-ready H.264 MP4 (faststart, longest side `width`, default 720) and a WebP poster. Optional start, duration (≤120 s), mute.
        api_response = api_instance.media_videos(file, idempotency_key=idempotency_key, width=width, start=start, duration=duration, mute=mute)
        print("The response of MediaApi->media_videos:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->media_videos: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **str**|  | 
 **idempotency_key** | **str**| A unique key per action (a UUID). A retry with the same key returns the first response (header &#x60;idempotent-replayed: true&#x60;) instead of running again; with a different request, a 409. Kept 24 hours. | [optional] 
 **width** | **int**| Longest side of the output in px (default 720). | [optional] 
 **start** | **float**| Seconds to skip from the start. | [optional] 
 **duration** | **float**| Seconds to keep (max 120). | [optional] 
 **mute** | **bool**| Drop the audio track. | [optional] 

### Return type

**object**

### Authorization

[personalKey](../README.md#personalKey), [atlas](../README.md#atlas)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Done. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |
**0** | An error. |  * RateLimit-Limit - Requests allowed in the current window. <br>  * RateLimit-Remaining - Requests left in the current window. <br>  * RateLimit-Reset - Seconds until the window resets. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

