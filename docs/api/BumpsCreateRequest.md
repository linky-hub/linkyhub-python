# BumpsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**product_id** | **str** | The product id. | 
**headline** | **str** |  | 
**description** | **str** |  | [optional] 
**discount_percent** | **int** |  | 

## Example

```python
from linkyhub_api.models.bumps_create_request import BumpsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BumpsCreateRequest from a JSON string
bumps_create_request_instance = BumpsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(BumpsCreateRequest.to_json())

# convert the object into a dict
bumps_create_request_dict = bumps_create_request_instance.to_dict()
# create an instance of BumpsCreateRequest from a dict
bumps_create_request_from_dict = BumpsCreateRequest.from_dict(bumps_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


