# BroadcastsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subject** | **str** |  | [optional] 
**body_text** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.broadcasts_update_request import BroadcastsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BroadcastsUpdateRequest from a JSON string
broadcasts_update_request_instance = BroadcastsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(BroadcastsUpdateRequest.to_json())

# convert the object into a dict
broadcasts_update_request_dict = broadcasts_update_request_instance.to_dict()
# create an instance of BroadcastsUpdateRequest from a dict
broadcasts_update_request_from_dict = BroadcastsUpdateRequest.from_dict(broadcasts_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


