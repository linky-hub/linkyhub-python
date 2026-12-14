# PagesThemeRequestThemeResponsiveMobileComponentsBehaviour


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**smooth_scroll** | **str** | Smooth scrolling to sections (never under reduced motion) | [optional] 
**anchor_offset** | **int** | Space kept above a section jumped to (clears sticky bars) (px, 0 to 200) | [optional] 
**scroll_snap** | **str** | Snap the page to blocks while scrolling | [optional] 
**snap_align** | **str** | Blocks snap to | [optional] 
**accordion_exclusive** | **str** | Opening a folder link closes the others | [optional] 
**in_app_browser_escape** | **str** | Instagram/TikTok in-app browser: prompt to open in the real browser | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_behaviour import PagesThemeRequestThemeResponsiveMobileComponentsBehaviour

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsBehaviour from a JSON string
pages_theme_request_theme_responsive_mobile_components_behaviour_instance = PagesThemeRequestThemeResponsiveMobileComponentsBehaviour.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsBehaviour.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_behaviour_dict = pages_theme_request_theme_responsive_mobile_components_behaviour_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsBehaviour from a dict
pages_theme_request_theme_responsive_mobile_components_behaviour_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsBehaviour.from_dict(pages_theme_request_theme_responsive_mobile_components_behaviour_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


