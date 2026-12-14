# linkyhub_api.SiteApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**site_check**](SiteApi.md#site_check) | **GET** /site/check | Fetches your saved site address like a visitor and reports what would break the proxied page: status, redirects leaving the path, Set-Cookie, canonical mismatch, a CSP that blocks Linky Hub assets, and whether two assets from the HTML load.
[**site_get**](SiteApi.md#site_get) | **GET** /site | Serving the page on your own site: its address there (the canonical) and ready-made setups. A proxy must send the &#x60;x-linkhub-proxy: 1&#x60; header.
[**site_proxy_snippet**](SiteApi.md#site_proxy_snippet) | **GET** /site/proxy-snippet | One ready-made proxy setup for serving the page at a path on your site: nginx, cloudflare-worker, vercel, next, caddy (or iframe). Serves /path and /path/ without a redirect, rewrites redirects, strips Cookie/Authorization and Set-Cookie, answers only on your host.
[**site_update**](SiteApi.md#site_update) | **PUT** /site | Set where the page lives on your own site (Pro); search engines are pointed there. An empty siteUrl clears it.


# **site_check**
> object site_check(url=url)

Fetches your saved site address like a visitor and reports what would break the proxied page: status, redirects leaving the path, Set-Cookie, canonical mismatch, a CSP that blocks Linky Hub assets, and whether two assets from the HTML load.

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
    api_instance = linkyhub_api.SiteApi(api_client)
    url = 'url_example' # str |  (optional)

    try:
        # Fetches your saved site address like a visitor and reports what would break the proxied page: status, redirects leaving the path, Set-Cookie, canonical mismatch, a CSP that blocks Linky Hub assets, and whether two assets from the HTML load.
        api_response = api_instance.site_check(url=url)
        print("The response of SiteApi->site_check:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SiteApi->site_check: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **url** | **str**|  | [optional] 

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

# **site_get**
> object site_get(path=path, subpages=subpages)

Serving the page on your own site: its address there (the canonical) and ready-made setups. A proxy must send the `x-linkhub-proxy: 1` header.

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
    api_instance = linkyhub_api.SiteApi(api_client)
    path = 'path_example' # str |  (optional)
    subpages = True # bool |  (optional)

    try:
        # Serving the page on your own site: its address there (the canonical) and ready-made setups. A proxy must send the `x-linkhub-proxy: 1` header.
        api_response = api_instance.site_get(path=path, subpages=subpages)
        print("The response of SiteApi->site_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SiteApi->site_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **path** | **str**|  | [optional] 
 **subpages** | **bool**|  | [optional] 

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

# **site_proxy_snippet**
> object site_proxy_snippet(platform, path=path, host=host, subpages=subpages)

One ready-made proxy setup for serving the page at a path on your site: nginx, cloudflare-worker, vercel, next, caddy (or iframe). Serves /path and /path/ without a redirect, rewrites redirects, strips Cookie/Authorization and Set-Cookie, answers only on your host.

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
    api_instance = linkyhub_api.SiteApi(api_client)
    platform = 'platform_example' # str | 
    path = 'path_example' # str |  (optional)
    host = 'host_example' # str |  (optional)
    subpages = True # bool |  (optional)

    try:
        # One ready-made proxy setup for serving the page at a path on your site: nginx, cloudflare-worker, vercel, next, caddy (or iframe). Serves /path and /path/ without a redirect, rewrites redirects, strips Cookie/Authorization and Set-Cookie, answers only on your host.
        api_response = api_instance.site_proxy_snippet(platform, path=path, host=host, subpages=subpages)
        print("The response of SiteApi->site_proxy_snippet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SiteApi->site_proxy_snippet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **platform** | **str**|  | 
 **path** | **str**|  | [optional] 
 **host** | **str**|  | [optional] 
 **subpages** | **bool**|  | [optional] 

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

# **site_update**
> object site_update(site_update_request, idempotency_key=idempotency_key)

Set where the page lives on your own site (Pro); search engines are pointed there. An empty siteUrl clears it.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.site_update_request import SiteUpdateRequest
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
    api_instance = linkyhub_api.SiteApi(api_client)
    site_update_request = linkyhub_api.SiteUpdateRequest() # SiteUpdateRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Set where the page lives on your own site (Pro); search engines are pointed there. An empty siteUrl clears it.
        api_response = api_instance.site_update(site_update_request, idempotency_key=idempotency_key)
        print("The response of SiteApi->site_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SiteApi->site_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **site_update_request** | [**SiteUpdateRequest**](SiteUpdateRequest.md)|  | 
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

