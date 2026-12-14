# PagesThemeRequestThemeResponsiveMobileComponentsJumpNav


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min_sections** | **str** | Jump menu: sections needed before it shows | [optional] 
**style** | **str** | Jump menu style | [optional] 
**sticky** | **str** | Jump menu stays on screen while scrolling | [optional] 
**active_highlight** | **str** | Jump menu highlights the section in view | [optional] 
**overflow_mobile** | **str** | Jump menu on phones (default scroll) | [optional] 
**overflow_desktop** | **str** | Jump menu on desktop (default wrap) | [optional] 
**align** | **str** | Jump menu alignment (default centre on desktop) | [optional] 
**sticky_offset** | **int** | Jump menu: distance from the top while sticky (px, 0 to 160) | [optional] 
**sticky_background** | **str** | Jump menu: background while sticky | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_jump_nav import PagesThemeRequestThemeResponsiveMobileComponentsJumpNav

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsJumpNav from a JSON string
pages_theme_request_theme_responsive_mobile_components_jump_nav_instance = PagesThemeRequestThemeResponsiveMobileComponentsJumpNav.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsJumpNav.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_jump_nav_dict = pages_theme_request_theme_responsive_mobile_components_jump_nav_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsJumpNav from a dict
pages_theme_request_theme_responsive_mobile_components_jump_nav_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsJumpNav.from_dict(pages_theme_request_theme_responsive_mobile_components_jump_nav_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


