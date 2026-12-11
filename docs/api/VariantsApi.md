# linkyhub_api.VariantsApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**variants_create**](VariantsApi.md#variants_create) | **POST** /products/{productId}/variants | Add a size, colour or other option. Buyers must then pick one at checkout.
[**variants_delete**](VariantsApi.md#variants_delete) | **DELETE** /variants/{variantId} | Delete a variant. Past orders keep their amounts.
[**variants_inventory**](VariantsApi.md#variants_inventory) | **PUT** /variants/{variantId}/inventory | Set one variant’s stock; null means untracked.
[**variants_update**](VariantsApi.md#variants_update) | **PATCH** /variants/{variantId} | Change a variant’s name, SKU, price, stock, order or availability.


# **variants_create**
> object variants_create(product_id, products_create_request_variants_inner, idempotency_key=idempotency_key)

Add a size, colour or other option. Buyers must then pick one at checkout.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.products_create_request_variants_inner import ProductsCreateRequestVariantsInner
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
    api_instance = linkyhub_api.VariantsApi(api_client)
    product_id = 'product_id_example' # str | 
    products_create_request_variants_inner = linkyhub_api.ProductsCreateRequestVariantsInner() # ProductsCreateRequestVariantsInner | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Add a size, colour or other option. Buyers must then pick one at checkout.
        api_response = api_instance.variants_create(product_id, products_create_request_variants_inner, idempotency_key=idempotency_key)
        print("The response of VariantsApi->variants_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VariantsApi->variants_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **product_id** | **str**|  | 
 **products_create_request_variants_inner** | [**ProductsCreateRequestVariantsInner**](ProductsCreateRequestVariantsInner.md)|  | 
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

# **variants_delete**
> object variants_delete(variant_id, idempotency_key=idempotency_key)

Delete a variant. Past orders keep their amounts.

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
    api_instance = linkyhub_api.VariantsApi(api_client)
    variant_id = 'variant_id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Delete a variant. Past orders keep their amounts.
        api_response = api_instance.variants_delete(variant_id, idempotency_key=idempotency_key)
        print("The response of VariantsApi->variants_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VariantsApi->variants_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **variant_id** | **str**|  | 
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

# **variants_inventory**
> object variants_inventory(variant_id, inventory_set_request, idempotency_key=idempotency_key)

Set one variant’s stock; null means untracked.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.inventory_set_request import InventorySetRequest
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
    api_instance = linkyhub_api.VariantsApi(api_client)
    variant_id = 'variant_id_example' # str | 
    inventory_set_request = linkyhub_api.InventorySetRequest() # InventorySetRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Set one variant’s stock; null means untracked.
        api_response = api_instance.variants_inventory(variant_id, inventory_set_request, idempotency_key=idempotency_key)
        print("The response of VariantsApi->variants_inventory:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VariantsApi->variants_inventory: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **variant_id** | **str**|  | 
 **inventory_set_request** | [**InventorySetRequest**](InventorySetRequest.md)|  | 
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

# **variants_update**
> object variants_update(variant_id, variants_update_request, idempotency_key=idempotency_key)

Change a variant’s name, SKU, price, stock, order or availability.

### Example

* Bearer Authentication (personalKey):
* OAuth Authentication (atlas):

```python
import linkyhub_api
from linkyhub_api.models.variants_update_request import VariantsUpdateRequest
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
    api_instance = linkyhub_api.VariantsApi(api_client)
    variant_id = 'variant_id_example' # str | 
    variants_update_request = linkyhub_api.VariantsUpdateRequest() # VariantsUpdateRequest | 
    idempotency_key = 'idempotency_key_example' # str | A unique key per action (a UUID). A retry with the same key returns the first response (header `idempotent-replayed: true`) instead of running again; with a different request, a 409. Kept 24 hours. (optional)

    try:
        # Change a variant’s name, SKU, price, stock, order or availability.
        api_response = api_instance.variants_update(variant_id, variants_update_request, idempotency_key=idempotency_key)
        print("The response of VariantsApi->variants_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VariantsApi->variants_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **variant_id** | **str**|  | 
 **variants_update_request** | [**VariantsUpdateRequest**](VariantsUpdateRequest.md)|  | 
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

