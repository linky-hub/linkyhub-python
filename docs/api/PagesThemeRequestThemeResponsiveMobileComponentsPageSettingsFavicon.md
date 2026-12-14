# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** | Tab and home-screen icon. Default avatar. | [optional] 
**url** | **str** | upload: the icon image. | [optional] 
**emoji** | **str** | emoji: the emoji. | [optional] 
**shape** | **str** | emoji/initial: tile shape. Default square. | [optional] 
**background** | **str** | emoji/initial: tile colour. Default the page accent. | [optional] 
**apple_background** | **str** | Home-screen / share-sheet PNG icon: colour behind transparent areas (iOS paints them black). Default the page background. | [optional] 
**apple_padding** | **int** | Home-screen PNG icon: inset in percent. Default 0. | [optional] 
**fallback** | **str** | No avatar: the Linky Hub icon (platform) or an initial tile in the accent colour. Default platform. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_favicon import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_favicon_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_favicon_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_favicon_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_favicon_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFavicon.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_favicon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


