# PagesThemeRequestThemeResponsiveMobileComponentsSheet


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**position** | **str** | Position | [optional] 
**max_width** | **int** | Max width (px, 320 to 768) | [optional] 
**padding** | **int** | Padding (px, 0 to 48) | [optional] 
**close_on_backdrop** | **str** | Tap outside closes | [optional] 
**swipe_to_close** | **str** | Swipe down closes (bottom sheets) | [optional] 
**close_icon** | **str** | Close icon | [optional] 
**close_style** | **str** | Close button | [optional] 
**title_size** | **str** | Title size | [optional] 
**show_handle** | **str** | Drag handle on bottom sheets | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_sheet import PagesThemeRequestThemeResponsiveMobileComponentsSheet

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsSheet from a JSON string
pages_theme_request_theme_responsive_mobile_components_sheet_instance = PagesThemeRequestThemeResponsiveMobileComponentsSheet.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsSheet.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_sheet_dict = pages_theme_request_theme_responsive_mobile_components_sheet_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsSheet from a dict
pages_theme_request_theme_responsive_mobile_components_sheet_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsSheet.from_dict(pages_theme_request_theme_responsive_mobile_components_sheet_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


