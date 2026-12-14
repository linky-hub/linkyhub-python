# PagesThemeRequestThemeResponsiveMobileComponentsPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**focus_color** | **str** | Focus ring colour | [optional] 
**focus_width** | **int** | Focus ring width (px, 0 to 6) | [optional] 
**focus_offset** | **int** | Focus ring offset (px, -2 to 8) | [optional] 
**focus_style** | **str** | Focus ring style (app &#x3D; the built-in indigo) | [optional] 
**focus_on_click** | **str** | Show the focus ring on click too (not only keyboard) | [optional] 
**selection_bg** | **str** | Selection background | [optional] 
**selection_text** | **str** | Selection text | [optional] 
**caret** | **str** | Caret | [optional] 
**scrollbar** | **str** | Page scrollbar | [optional] 
**scrollbar_width** | **int** | Page scrollbar width (px, 2 to 20) | [optional] 
**scrollbar_track** | **str** | Page scrollbar track | [optional] 
**scrollbar_thumb** | **str** | Page scrollbar thumb | [optional] 
**scrollbar_radius** | **int** | Page scrollbar radius (px, 0 to 12) | [optional] 
**link_color** | **str** | Link colour | [optional] 
**link_hover_color** | **str** | Link hover colour | [optional] 
**link_underline** | **str** | Link underline | [optional] 
**cursor** | **str** | Cursor | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page import PagesThemeRequestThemeResponsiveMobileComponentsPage

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPage from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_instance = PagesThemeRequestThemeResponsiveMobileComponentsPage.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPage.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_dict = pages_theme_request_theme_responsive_mobile_components_page_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPage from a dict
pages_theme_request_theme_responsive_mobile_components_page_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPage.from_dict(pages_theme_request_theme_responsive_mobile_components_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


