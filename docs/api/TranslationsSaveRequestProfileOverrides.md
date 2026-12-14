# TranslationsSaveRequestProfileOverrides


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** |  | [optional] 
**bio** | **str** |  | [optional] 
**labels** | [**TranslationsSaveRequestProfileOverridesLabels**](TranslationsSaveRequestProfileOverridesLabels.md) |  | [optional] 
**og_image_url** | **str** | This language’s own share image (http(s)). Unset &#x3D; the page’s. | [optional] 
**og_image_alt** | **str** | This language’s share image alt text. | [optional] 

## Example

```python
from linkyhub_api.models.translations_save_request_profile_overrides import TranslationsSaveRequestProfileOverrides

# TODO update the JSON string below
json = "{}"
# create an instance of TranslationsSaveRequestProfileOverrides from a JSON string
translations_save_request_profile_overrides_instance = TranslationsSaveRequestProfileOverrides.from_json(json)
# print the JSON string representation of the object
print(TranslationsSaveRequestProfileOverrides.to_json())

# convert the object into a dict
translations_save_request_profile_overrides_dict = translations_save_request_profile_overrides_instance.to_dict()
# create an instance of TranslationsSaveRequestProfileOverrides from a dict
translations_save_request_profile_overrides_from_dict = TranslationsSaveRequestProfileOverrides.from_dict(translations_save_request_profile_overrides_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


