# BroadcastsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subject** | **str** |  | 
**body_text** | **str** |  | 

## Example

```python
from linkyhub_api.models.broadcasts_create_request import BroadcastsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BroadcastsCreateRequest from a JSON string
broadcasts_create_request_instance = BroadcastsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(BroadcastsCreateRequest.to_json())

# convert the object into a dict
broadcasts_create_request_dict = broadcasts_create_request_instance.to_dict()
# create an instance of BroadcastsCreateRequest from a dict
broadcasts_create_request_from_dict = BroadcastsCreateRequest.from_dict(broadcasts_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


