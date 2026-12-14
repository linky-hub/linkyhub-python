# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa

Home-screen app (web app manifest).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Serve a web app manifest so the page can be added to a home screen with its own name and icon. Default true. | [optional] 
**display** | **str** | How it opens from the home screen. Default browser. | [optional] 
**short_name** | **str** | Name under the home-screen icon. Default the display name, clipped to 12. | [optional] 
**maskable_padding** | **int** | Android adaptive icon: safe-zone inset in percent. Default 10. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_pwa import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_pwa_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_pwa_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_pwa_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_pwa_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPwa.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_pwa_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


