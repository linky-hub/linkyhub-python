# PagesThemeRequestThemeResponsiveMobileComponentsControls


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accent** | **str** | Checked colour | [optional] 
**mark** | **str** | Check mark / knob | [optional] 
**border** | **str** | Border | [optional] 
**bg** | **str** | Unchecked fill | [optional] 
**size** | **int** | Size (px, 12 to 32) | [optional] 
**checkbox_radius** | **int** | Checkbox radius (px, 0 to 16) | [optional] 
**check_style** | **str** | Check style | [optional] 
**switch_radius** | **int** | Switch radius (px, 0 to 16) | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_controls import PagesThemeRequestThemeResponsiveMobileComponentsControls

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsControls from a JSON string
pages_theme_request_theme_responsive_mobile_components_controls_instance = PagesThemeRequestThemeResponsiveMobileComponentsControls.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsControls.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_controls_dict = pages_theme_request_theme_responsive_mobile_components_controls_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsControls from a dict
pages_theme_request_theme_responsive_mobile_components_controls_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsControls.from_dict(pages_theme_request_theme_responsive_mobile_components_controls_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


