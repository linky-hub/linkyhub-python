# linkyhub_api.DefaultApi

All URIs are relative to *https://linkyhub.net/api/v3*

Method | HTTP request | Description
------------- | ------------- | -------------
[**webhook_event_registration**](DefaultApi.md#webhook_event_registration) | **POST** /event.registration | Delivered by Atlas as &#x60;event.registration&#x60; to apps granted events:read.
[**webhook_inventory_low**](DefaultApi.md#webhook_inventory_low) | **POST** /inventory.low | Delivered by Atlas as &#x60;inventory.low&#x60; to apps granted products:read.
[**webhook_link_clicked**](DefaultApi.md#webhook_link_clicked) | **POST** /link.clicked | Delivered by Atlas as &#x60;link.clicked&#x60; to apps granted analytics:read.
[**webhook_order_fulfilled**](DefaultApi.md#webhook_order_fulfilled) | **POST** /order.fulfilled | Delivered by Atlas as &#x60;order.fulfilled&#x60; to apps granted orders:read.
[**webhook_order_paid**](DefaultApi.md#webhook_order_paid) | **POST** /order.paid | Delivered by Atlas as &#x60;order.paid&#x60; to apps granted orders:read.
[**webhook_order_refunded**](DefaultApi.md#webhook_order_refunded) | **POST** /order.refunded | Delivered by Atlas as &#x60;order.refunded&#x60; to apps granted orders:read.
[**webhook_product_updated**](DefaultApi.md#webhook_product_updated) | **POST** /product.updated | Delivered by Atlas as &#x60;product.updated&#x60; to apps granted products:read.
[**webhook_subscriber_created**](DefaultApi.md#webhook_subscriber_created) | **POST** /subscriber.created | Delivered by Atlas as &#x60;subscriber.created&#x60; to apps granted audience:read.


# **webhook_event_registration**
> webhook_event_registration(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `event.registration` to apps granted events:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `event.registration` to apps granted events:read.
        api_instance.webhook_event_registration(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_event_registration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_inventory_low**
> webhook_inventory_low(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `inventory.low` to apps granted products:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `inventory.low` to apps granted products:read.
        api_instance.webhook_inventory_low(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_inventory_low: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_link_clicked**
> webhook_link_clicked(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `link.clicked` to apps granted analytics:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `link.clicked` to apps granted analytics:read.
        api_instance.webhook_link_clicked(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_link_clicked: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_order_fulfilled**
> webhook_order_fulfilled(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `order.fulfilled` to apps granted orders:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `order.fulfilled` to apps granted orders:read.
        api_instance.webhook_order_fulfilled(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_order_fulfilled: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_order_paid**
> webhook_order_paid(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `order.paid` to apps granted orders:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `order.paid` to apps granted orders:read.
        api_instance.webhook_order_paid(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_order_paid: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_order_refunded**
> webhook_order_refunded(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `order.refunded` to apps granted orders:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `order.refunded` to apps granted orders:read.
        api_instance.webhook_order_refunded(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_order_refunded: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_product_updated**
> webhook_product_updated(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `product.updated` to apps granted products:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `product.updated` to apps granted products:read.
        api_instance.webhook_product_updated(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_product_updated: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhook_subscriber_created**
> webhook_subscriber_created(webhook_order_paid_request=webhook_order_paid_request)

Delivered by Atlas as `subscriber.created` to apps granted audience:read.

### Example


```python
import linkyhub_api
from linkyhub_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://linkyhub.net/api/v3
# See configuration.py for a list of all supported configuration parameters.
configuration = linkyhub_api.Configuration(
    host = "https://linkyhub.net/api/v3"
)


# Enter a context with an instance of the API client
with linkyhub_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = linkyhub_api.DefaultApi(api_client)
    webhook_order_paid_request = linkyhub_api.WebhookOrderPaidRequest() # WebhookOrderPaidRequest |  (optional)

    try:
        # Delivered by Atlas as `subscriber.created` to apps granted audience:read.
        api_instance.webhook_subscriber_created(webhook_order_paid_request=webhook_order_paid_request)
    except Exception as e:
        print("Exception when calling DefaultApi->webhook_subscriber_created: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_order_paid_request** | [**WebhookOrderPaidRequest**](WebhookOrderPaidRequest.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**2XX** | Received. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

