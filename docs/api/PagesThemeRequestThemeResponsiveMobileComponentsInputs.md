# PagesThemeRequestThemeResponsiveMobileComponentsInputs


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bg** | **str** | Background | [optional] 
**text** | **str** | Text | [optional] 
**placeholder** | **str** | Placeholder | [optional] 
**border_color** | **str** | Border colour | [optional] 
**border_width** | **int** | Border width (px, 0 to 8) | [optional] 
**border_style** | **str** | Border style | [optional] 
**radius** | **int** | Radius (px, 0 to 40) | [optional] 
**padding_y** | **int** | Padding (vertical) (px, 0 to 32) | [optional] 
**padding_x** | **int** | Padding (horizontal) (px, 0 to 40) | [optional] 
**focus_color** | **str** | Focus ring colour | [optional] 
**focus_width** | **int** | Focus ring width (px, 0 to 8) | [optional] 
**focus_offset** | **int** | Focus ring offset (px, -4 to 8) | [optional] 
**shadow** | **str** | Shadow | [optional] 
**blur** | **int** | Glass blur (px, 0 to 40) | [optional] 
**error_color** | **str** | Error colour | [optional] 
**scheme** | **str** | Date/time picker scheme | [optional] 
**font_size** | **int** | Text size (px, 12 to 20) | [optional] 
**hover_border_color** | **str** | Border colour on hover | [optional] 
**label_color** | **str** | Label colour | [optional] 
**label_size** | **int** | Label size (px, 10 to 18) | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_inputs import PagesThemeRequestThemeResponsiveMobileComponentsInputs

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsInputs from a JSON string
pages_theme_request_theme_responsive_mobile_components_inputs_instance = PagesThemeRequestThemeResponsiveMobileComponentsInputs.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsInputs.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_inputs_dict = pages_theme_request_theme_responsive_mobile_components_inputs_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsInputs from a dict
pages_theme_request_theme_responsive_mobile_components_inputs_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsInputs.from_dict(pages_theme_request_theme_responsive_mobile_components_inputs_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


