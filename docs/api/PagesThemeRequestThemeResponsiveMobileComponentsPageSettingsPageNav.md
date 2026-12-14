# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav

A menu of your extra pages (/{username}/{slug}) on the home page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Home page: show a menu of your extra pages. Default false. | [optional] 
**position** | **str** | Home page: where the menu sits. Default under-header. | [optional] 
**style** | **str** | Home page: how the menu looks. Default pills. | [optional] 
**align** | **str** | Home page: menu alignment. Default center. | [optional] 
**show_in_nav** | **bool** | Extra page: list it in the home page menu. Default true. | [optional] 
**label** | **str** | Extra page: its name in the menu. Default its search title, else its address. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_page_nav import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_page_nav_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_page_nav_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_page_nav_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_page_nav_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPageNav.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_page_nav_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


