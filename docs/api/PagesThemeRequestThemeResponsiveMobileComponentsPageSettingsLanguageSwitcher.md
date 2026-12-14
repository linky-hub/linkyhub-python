# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**position** | **str** | Default bottom. top: above the header; under-header: between header and blocks; top-right: pinned corner. | [optional] 
**style** | **str** | Default pills. | [optional] 
**align** | **str** | Horizontal alignment. auto: in the page flow it follows the profile header (centred by default); pinned (top-right, floating) it stays in the right corner. Default auto. | [optional] 
**label** | **str** | How languages are named. Default native (Deutsch). | [optional] 
**auto_detect** | **str** | Match the visitor’s browser language: off, suggest it in a bar, or redirect on the first visit. Default off. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_language_switcher import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_language_switcher_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_language_switcher_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_language_switcher_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_language_switcher_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsLanguageSwitcher.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_language_switcher_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


