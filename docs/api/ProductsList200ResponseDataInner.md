# ProductsList200ResponseDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**block_id** | **str** |  | 
**kind** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**images** | [**List[ProductsList200ResponseDataInnerImagesInner]**](ProductsList200ResponseDataInnerImagesInner.md) |  | 
**price_cents** | **int** |  | 
**compare_at_cents** | **int** |  | 
**currency** | **str** |  | 
**is_active** | **bool** |  | 
**is_physical** | **bool** |  | 
**sold_out** | **bool** |  | 
**inventory** | **int** |  | 
**variants** | [**List[ProductsList200ResponseDataInnerVariantsInner]**](ProductsList200ResponseDataInnerVariantsInner.md) |  | 
**sales_count** | **int** |  | 
**source** | **str** |  | 
**editable_in_place** | **bool** |  | 
**external_id** | **str** | Your own id for the product, as you set it. Other apps never see it. | 
**url** | **str** | The product on the creator’s public page; null when no block sells it. | 
**updated_at** | **datetime** | The latest change to the product or any of its variants. | 

## Example

```python
from linkyhub_api.models.products_list200_response_data_inner import ProductsList200ResponseDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsList200ResponseDataInner from a JSON string
products_list200_response_data_inner_instance = ProductsList200ResponseDataInner.from_json(json)
# print the JSON string representation of the object
print(ProductsList200ResponseDataInner.to_json())

# convert the object into a dict
products_list200_response_data_inner_dict = products_list200_response_data_inner_instance.to_dict()
# create an instance of ProductsList200ResponseDataInner from a dict
products_list200_response_data_inner_from_dict = ProductsList200ResponseDataInner.from_dict(products_list200_response_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


