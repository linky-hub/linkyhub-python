# DraftsSaveRequestTranslationsInnerProfileOverrides


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** |  | [optional] 
**bio** | **str** |  | [optional] 
**labels** | [**DraftsSaveRequestTranslationsInnerProfileOverridesLabels**](DraftsSaveRequestTranslationsInnerProfileOverridesLabels.md) |  | [optional] 
**og_image_url** | **str** |  | [optional] 
**og_image_alt** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.drafts_save_request_translations_inner_profile_overrides import DraftsSaveRequestTranslationsInnerProfileOverrides

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequestTranslationsInnerProfileOverrides from a JSON string
drafts_save_request_translations_inner_profile_overrides_instance = DraftsSaveRequestTranslationsInnerProfileOverrides.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequestTranslationsInnerProfileOverrides.to_json())

# convert the object into a dict
drafts_save_request_translations_inner_profile_overrides_dict = drafts_save_request_translations_inner_profile_overrides_instance.to_dict()
# create an instance of DraftsSaveRequestTranslationsInnerProfileOverrides from a dict
drafts_save_request_translations_inner_profile_overrides_from_dict = DraftsSaveRequestTranslationsInnerProfileOverrides.from_dict(drafts_save_request_translations_inner_profile_overrides_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


