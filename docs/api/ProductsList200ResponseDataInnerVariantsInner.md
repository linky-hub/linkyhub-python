# ProductsList200ResponseDataInnerVariantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**name** | **str** |  | 
**sku** | **str** |  | 
**price_cents** | **int** |  | 
**compare_at_cents** | **int** |  | 
**inventory** | **int** |  | 
**position** | **int** |  | 
**is_active** | **bool** |  | 

## Example

```python
from linkyhub_api.models.products_list200_response_data_inner_variants_inner import ProductsList200ResponseDataInnerVariantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsList200ResponseDataInnerVariantsInner from a JSON string
products_list200_response_data_inner_variants_inner_instance = ProductsList200ResponseDataInnerVariantsInner.from_json(json)
# print the JSON string representation of the object
print(ProductsList200ResponseDataInnerVariantsInner.to_json())

# convert the object into a dict
products_list200_response_data_inner_variants_inner_dict = products_list200_response_data_inner_variants_inner_instance.to_dict()
# create an instance of ProductsList200ResponseDataInnerVariantsInner from a dict
products_list200_response_data_inner_variants_inner_from_dict = ProductsList200ResponseDataInnerVariantsInner.from_dict(products_list200_response_data_inner_variants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


