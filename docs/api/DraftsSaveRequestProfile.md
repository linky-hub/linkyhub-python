# DraftsSaveRequestProfile

displayName, bio, avatar (URL) and socials (platform → URL; replaces the set). null clears a field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** |  | [optional] 
**bio** | **str** |  | [optional] 
**avatar** | **str** |  | [optional] 
**socials** | **Dict[str, str]** | Platform → URL, in display order. Replaces the whole set. | [optional] 

## Example

```python
from linkyhub_api.models.drafts_save_request_profile import DraftsSaveRequestProfile

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequestProfile from a JSON string
drafts_save_request_profile_instance = DraftsSaveRequestProfile.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequestProfile.to_json())

# convert the object into a dict
drafts_save_request_profile_dict = drafts_save_request_profile_instance.to_dict()
# create an instance of DraftsSaveRequestProfile from a dict
drafts_save_request_profile_from_dict = DraftsSaveRequestProfile.from_dict(drafts_save_request_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


