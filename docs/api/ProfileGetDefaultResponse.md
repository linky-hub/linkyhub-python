# ProfileGetDefaultResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** | A stable code to branch on, e.g. insufficient_scope. | 
**message** | **str** | A sentence to show a person. | 

## Example

```python
from linkyhub_api.models.profile_get_default_response import ProfileGetDefaultResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ProfileGetDefaultResponse from a JSON string
profile_get_default_response_instance = ProfileGetDefaultResponse.from_json(json)
# print the JSON string representation of the object
print(ProfileGetDefaultResponse.to_json())

# convert the object into a dict
profile_get_default_response_dict = profile_get_default_response_instance.to_dict()
# create an instance of ProfileGetDefaultResponse from a dict
profile_get_default_response_from_dict = ProfileGetDefaultResponse.from_dict(profile_get_default_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


