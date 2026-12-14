# DraftsSaveRequestTranslationsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**locale** | **str** |  | 
**profile_overrides** | [**DraftsSaveRequestTranslationsInnerProfileOverrides**](DraftsSaveRequestTranslationsInnerProfileOverrides.md) |  | [optional] 
**seo_title** | **str** |  | [optional] 
**seo_description** | **str** |  | [optional] 
**is_published** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.drafts_save_request_translations_inner import DraftsSaveRequestTranslationsInner

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequestTranslationsInner from a JSON string
drafts_save_request_translations_inner_instance = DraftsSaveRequestTranslationsInner.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequestTranslationsInner.to_json())

# convert the object into a dict
drafts_save_request_translations_inner_dict = drafts_save_request_translations_inner_instance.to_dict()
# create an instance of DraftsSaveRequestTranslationsInner from a dict
drafts_save_request_translations_inner_from_dict = DraftsSaveRequestTranslationsInner.from_dict(drafts_save_request_translations_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


