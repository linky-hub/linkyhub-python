# EventsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**description** | **str** |  | [optional] 
**slug** | **str** |  | 
**starts_at** | **datetime** |  | 
**ends_at** | **datetime** |  | 
**timezone** | **str** |  | 
**join_url** | **str** |  | [optional] 
**replay_url** | **str** |  | [optional] 
**capacity** | **int** |  | [optional] 
**price_cents** | **int** |  | [optional] 
**currency** | **str** |  | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.events_create_request import EventsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EventsCreateRequest from a JSON string
events_create_request_instance = EventsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(EventsCreateRequest.to_json())

# convert the object into a dict
events_create_request_dict = events_create_request_instance.to_dict()
# create an instance of EventsCreateRequest from a dict
events_create_request_from_dict = EventsCreateRequest.from_dict(events_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


