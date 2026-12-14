# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi

Editor AI helpers on the creator’s own key (Integrations → AI).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_alt** | **bool** | Write alt text with the creator’s own AI key when an image is added. Default false. | [optional] 
**auto_alt_overwrite** | **bool** | Auto alt text replaces alt text already written. Default false. | [optional] 
**seo_suggest** | **bool** | Offer “Draft with AI” for the search title and description when an AI key is connected. Default true. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_ai import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_ai_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_ai_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_ai_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_ai_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAi.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_ai_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


