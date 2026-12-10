# DiscountsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | 
**kind** | **str** |  | 
**value** | **int** | 1–100 for PERCENT; minor units for FIXED. | 
**currency** | **str** |  | [optional] 
**max_redemptions** | **int** |  | [optional] 
**max_per_buyer** | **int** |  | [optional] 
**min_subtotal_cents** | **int** |  | [optional] 
**starts_at** | **datetime** |  | [optional] 
**ends_at** | **datetime** |  | [optional] 
**product_ids** | **List[str]** | Omitted: every product. | [optional] 

## Example

```python
from linkyhub_api.models.discounts_create_request import DiscountsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DiscountsCreateRequest from a JSON string
discounts_create_request_instance = DiscountsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(DiscountsCreateRequest.to_json())

# convert the object into a dict
discounts_create_request_dict = discounts_create_request_instance.to_dict()
# create an instance of DiscountsCreateRequest from a dict
discounts_create_request_from_dict = DiscountsCreateRequest.from_dict(discounts_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


