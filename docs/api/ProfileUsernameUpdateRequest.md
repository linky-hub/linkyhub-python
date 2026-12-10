# ProfileUsernameUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** |  | 

## Example

```python
from linkyhub_api.models.profile_username_update_request import ProfileUsernameUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ProfileUsernameUpdateRequest from a JSON string
profile_username_update_request_instance = ProfileUsernameUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(ProfileUsernameUpdateRequest.to_json())

# convert the object into a dict
profile_username_update_request_dict = profile_username_update_request_instance.to_dict()
# create an instance of ProfileUsernameUpdateRequest from a dict
profile_username_update_request_from_dict = ProfileUsernameUpdateRequest.from_dict(profile_username_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


