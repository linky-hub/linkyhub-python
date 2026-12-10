# DiscountsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_active** | **bool** |  | 

## Example

```python
from linkyhub_api.models.discounts_update_request import DiscountsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DiscountsUpdateRequest from a JSON string
discounts_update_request_instance = DiscountsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(DiscountsUpdateRequest.to_json())

# convert the object into a dict
discounts_update_request_dict = discounts_update_request_instance.to_dict()
# create an instance of DiscountsUpdateRequest from a dict
discounts_update_request_from_dict = DiscountsUpdateRequest.from_dict(discounts_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


