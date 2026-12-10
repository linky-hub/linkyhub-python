# TeamsBrandingUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**logo_url** | **str** | Null removes it. | [optional] 
**brand_colors** | **Dict[str, str]** |  | [optional] 

## Example

```python
from linkyhub_api.models.teams_branding_update_request import TeamsBrandingUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsBrandingUpdateRequest from a JSON string
teams_branding_update_request_instance = TeamsBrandingUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(TeamsBrandingUpdateRequest.to_json())

# convert the object into a dict
teams_branding_update_request_dict = teams_branding_update_request_instance.to_dict()
# create an instance of TeamsBrandingUpdateRequest from a dict
teams_branding_update_request_from_dict = TeamsBrandingUpdateRequest.from_dict(teams_branding_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


