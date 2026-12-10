# TeamsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 

## Example

```python
from linkyhub_api.models.teams_create_request import TeamsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsCreateRequest from a JSON string
teams_create_request_instance = TeamsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(TeamsCreateRequest.to_json())

# convert the object into a dict
teams_create_request_dict = teams_create_request_instance.to_dict()
# create an instance of TeamsCreateRequest from a dict
teams_create_request_from_dict = TeamsCreateRequest.from_dict(teams_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


