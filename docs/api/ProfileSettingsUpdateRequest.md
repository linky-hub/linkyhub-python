# ProfileSettingsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timezone** | **str** |  | [optional] 
**language** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.profile_settings_update_request import ProfileSettingsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ProfileSettingsUpdateRequest from a JSON string
profile_settings_update_request_instance = ProfileSettingsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(ProfileSettingsUpdateRequest.to_json())

# convert the object into a dict
profile_settings_update_request_dict = profile_settings_update_request_instance.to_dict()
# create an instance of ProfileSettingsUpdateRequest from a dict
profile_settings_update_request_from_dict = ProfileSettingsUpdateRequest.from_dict(profile_settings_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


