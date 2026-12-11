# ShopifyConnectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**shop_domain** | **str** | e.g. my-store.myshopify.com | 
**access_token** | **str** |  | 

## Example

```python
from linkyhub_api.models.shopify_connect_request import ShopifyConnectRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ShopifyConnectRequest from a JSON string
shopify_connect_request_instance = ShopifyConnectRequest.from_json(json)
# print the JSON string representation of the object
print(ShopifyConnectRequest.to_json())

# convert the object into a dict
shopify_connect_request_dict = shopify_connect_request_instance.to_dict()
# create an instance of ShopifyConnectRequest from a dict
shopify_connect_request_from_dict = ShopifyConnectRequest.from_dict(shopify_connect_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


