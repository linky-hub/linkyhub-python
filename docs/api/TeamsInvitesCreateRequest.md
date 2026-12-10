# TeamsInvitesCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | 
**role** | **str** |  | 

## Example

```python
from linkyhub_api.models.teams_invites_create_request import TeamsInvitesCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsInvitesCreateRequest from a JSON string
teams_invites_create_request_instance = TeamsInvitesCreateRequest.from_json(json)
# print the JSON string representation of the object
print(TeamsInvitesCreateRequest.to_json())

# convert the object into a dict
teams_invites_create_request_dict = teams_invites_create_request_instance.to_dict()
# create an instance of TeamsInvitesCreateRequest from a dict
teams_invites_create_request_from_dict = TeamsInvitesCreateRequest.from_dict(teams_invites_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


