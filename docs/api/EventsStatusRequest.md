# EventsStatusRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 

## Example

```python
from linkyhub_api.models.events_status_request import EventsStatusRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EventsStatusRequest from a JSON string
events_status_request_instance = EventsStatusRequest.from_json(json)
# print the JSON string representation of the object
print(EventsStatusRequest.to_json())

# convert the object into a dict
events_status_request_dict = events_status_request_instance.to_dict()
# create an instance of EventsStatusRequest from a dict
events_status_request_from_dict = EventsStatusRequest.from_dict(events_status_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


