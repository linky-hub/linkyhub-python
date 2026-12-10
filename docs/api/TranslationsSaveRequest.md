# TranslationsSaveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**profile_overrides** | [**TranslationsSaveRequestProfileOverrides**](TranslationsSaveRequestProfileOverrides.md) |  | [optional] 
**block_overrides** | **Dict[str, object]** | By block id: translated values for the keys translations.list names. | [optional] 
**seo_title** | **str** |  | [optional] 
**seo_description** | **str** |  | [optional] 
**is_published** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.translations_save_request import TranslationsSaveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TranslationsSaveRequest from a JSON string
translations_save_request_instance = TranslationsSaveRequest.from_json(json)
# print the JSON string representation of the object
print(TranslationsSaveRequest.to_json())

# convert the object into a dict
translations_save_request_dict = translations_save_request_instance.to_dict()
# create an instance of TranslationsSaveRequest from a dict
translations_save_request_from_dict = TranslationsSaveRequest.from_dict(translations_save_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


