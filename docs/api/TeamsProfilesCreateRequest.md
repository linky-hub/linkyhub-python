# TeamsProfilesCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** |  | 

## Example

```python
from linkyhub_api.models.teams_profiles_create_request import TeamsProfilesCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsProfilesCreateRequest from a JSON string
teams_profiles_create_request_instance = TeamsProfilesCreateRequest.from_json(json)
# print the JSON string representation of the object
print(TeamsProfilesCreateRequest.to_json())

# convert the object into a dict
teams_profiles_create_request_dict = teams_profiles_create_request_instance.to_dict()
# create an instance of TeamsProfilesCreateRequest from a dict
teams_profiles_create_request_from_dict = TeamsProfilesCreateRequest.from_dict(teams_profiles_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


