# HooksSubscribeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**events** | **List[str]** |  | 
**source** | **str** | Who subscribed, e.g. zapier. | [optional] 

## Example

```python
from linkyhub_api.models.hooks_subscribe_request import HooksSubscribeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of HooksSubscribeRequest from a JSON string
hooks_subscribe_request_instance = HooksSubscribeRequest.from_json(json)
# print the JSON string representation of the object
print(HooksSubscribeRequest.to_json())

# convert the object into a dict
hooks_subscribe_request_dict = hooks_subscribe_request_instance.to_dict()
# create an instance of HooksSubscribeRequest from a dict
hooks_subscribe_request_from_dict = HooksSubscribeRequest.from_dict(hooks_subscribe_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


