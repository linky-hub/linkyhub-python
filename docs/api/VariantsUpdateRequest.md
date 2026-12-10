# VariantsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Shown to buyers, e.g. \&quot;Large / Blue\&quot;. | [optional] 
**sku** | **str** |  | [optional] 
**price_cents** | **int** | Null or omitted: the product price. | [optional] 
**compare_at_cents** | **int** |  | [optional] 
**inventory** | **int** | Null or omitted: untracked. | [optional] 
**is_active** | **bool** |  | [optional] 
**position** | **int** |  | [optional] 

## Example

```python
from linkyhub_api.models.variants_update_request import VariantsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of VariantsUpdateRequest from a JSON string
variants_update_request_instance = VariantsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(VariantsUpdateRequest.to_json())

# convert the object into a dict
variants_update_request_dict = variants_update_request_instance.to_dict()
# create an instance of VariantsUpdateRequest from a dict
variants_update_request_from_dict = VariantsUpdateRequest.from_dict(variants_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


