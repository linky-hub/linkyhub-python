# TeamsMembersUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**role** | **str** |  | 

## Example

```python
from linkyhub_api.models.teams_members_update_request import TeamsMembersUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsMembersUpdateRequest from a JSON string
teams_members_update_request_instance = TeamsMembersUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(TeamsMembersUpdateRequest.to_json())

# convert the object into a dict
teams_members_update_request_dict = teams_members_update_request_instance.to_dict()
# create an instance of TeamsMembersUpdateRequest from a dict
teams_members_update_request_from_dict = TeamsMembersUpdateRequest.from_dict(teams_members_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


