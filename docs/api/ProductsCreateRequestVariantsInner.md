# ProductsCreateRequestVariantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Shown to buyers, e.g. \&quot;Large / Blue\&quot;. | 
**sku** | **str** |  | [optional] 
**price_cents** | **int** | Null or omitted: the product price. | [optional] 
**compare_at_cents** | **int** |  | [optional] 
**inventory** | **int** | Null or omitted: untracked. | [optional] 
**is_active** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.products_create_request_variants_inner import ProductsCreateRequestVariantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsCreateRequestVariantsInner from a JSON string
products_create_request_variants_inner_instance = ProductsCreateRequestVariantsInner.from_json(json)
# print the JSON string representation of the object
print(ProductsCreateRequestVariantsInner.to_json())

# convert the object into a dict
products_create_request_variants_inner_dict = products_create_request_variants_inner_instance.to_dict()
# create an instance of ProductsCreateRequestVariantsInner from a dict
products_create_request_variants_inner_from_dict = ProductsCreateRequestVariantsInner.from_dict(products_create_request_variants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


