# ProductsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**description** | **str** | Plain text; line breaks are kept. | [optional] 
**images** | [**List[ProductsCreateRequestImagesInner]**](ProductsCreateRequestImagesInner.md) | The whole gallery, cover first. | [optional] 
**price_cents** | **int** | In the smallest currency unit: 12.50 is 1250. | 
**compare_at_cents** | **int** | Shown struck through. Null clears it. | [optional] 
**currency** | **str** | ISO 4217. Defaults to USD. | [optional] 
**sold_out** | **bool** |  | [optional] 
**allow_custom_amount** | **bool** | Pay what you want: the buyer picks the amount. | [optional] 
**minimum_cents** | **int** | With allowCustomAmount: the lowest amount accepted. | [optional] 
**is_physical** | **bool** | Shipped goods: checkout collects a shipping address and the order waits for fulfilment. | [optional] 
**inventory** | **int** | Units in stock; null for unlimited. | [optional] 
**page_id** | **str** | Defaults to the main page. | [optional] 
**variants** | [**List[ProductsCreateRequestVariantsInner]**](ProductsCreateRequestVariantsInner.md) |  | [optional] 
**external_id** | **str** | Your own id for it, unique per creator for your app. | [optional] 

## Example

```python
from linkyhub_api.models.products_create_request import ProductsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsCreateRequest from a JSON string
products_create_request_instance = ProductsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(ProductsCreateRequest.to_json())

# convert the object into a dict
products_create_request_dict = products_create_request_instance.to_dict()
# create an instance of ProductsCreateRequest from a dict
products_create_request_from_dict = ProductsCreateRequest.from_dict(products_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


