# BroadcastsScheduleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scheduled_for** | **datetime** |  | [optional] 

## Example

```python
from linkyhub_api.models.broadcasts_schedule_request import BroadcastsScheduleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BroadcastsScheduleRequest from a JSON string
broadcasts_schedule_request_instance = BroadcastsScheduleRequest.from_json(json)
# print the JSON string representation of the object
print(BroadcastsScheduleRequest.to_json())

# convert the object into a dict
broadcasts_schedule_request_dict = broadcasts_schedule_request_instance.to_dict()
# create an instance of BroadcastsScheduleRequest from a dict
broadcasts_schedule_request_from_dict = BroadcastsScheduleRequest.from_dict(broadcasts_schedule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


