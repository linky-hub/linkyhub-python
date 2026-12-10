# ProductsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**description** | **str** | Plain text; line breaks are kept. | [optional] 
**images** | [**List[ProductsCreateRequestImagesInner]**](ProductsCreateRequestImagesInner.md) | The whole gallery, cover first. | [optional] 
**price_cents** | **int** | In the smallest currency unit: 12.50 is 1250. | [optional] 
**compare_at_cents** | **int** | Shown struck through. Null clears it. | [optional] 
**currency** | **str** | ISO 4217. Defaults to USD. | [optional] 
**sold_out** | **bool** |  | [optional] 
**allow_custom_amount** | **bool** | Pay what you want: the buyer picks the amount. | [optional] 
**minimum_cents** | **int** | With allowCustomAmount: the lowest amount accepted. | [optional] 
**is_physical** | **bool** | Shipped goods: checkout collects a shipping address and the order waits for fulfilment. | [optional] 
**is_active** | **bool** | False hides it without deleting it. | [optional] 
**external_id** | **str** | Your own id for it; null clears it. | [optional] 

## Example

```python
from linkyhub_api.models.products_update_request import ProductsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsUpdateRequest from a JSON string
products_update_request_instance = ProductsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(ProductsUpdateRequest.to_json())

# convert the object into a dict
products_update_request_dict = products_update_request_instance.to_dict()
# create an instance of ProductsUpdateRequest from a dict
products_update_request_from_dict = ProductsUpdateRequest.from_dict(products_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


