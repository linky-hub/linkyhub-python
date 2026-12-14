# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reduced_motion** | **str** | respect: page effects stop for visitors who ask for reduced motion. essentialOnly: for them, every animation and movement on the page stops too, keeping only colour and opacity changes. Default respect. | [optional] 
**show_motion_toggle** | **bool** | A visible pause-motion switch for visitors. Default false. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_accessibility import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_accessibility_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_accessibility_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_accessibility_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_accessibility_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAccessibility.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_accessibility_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


