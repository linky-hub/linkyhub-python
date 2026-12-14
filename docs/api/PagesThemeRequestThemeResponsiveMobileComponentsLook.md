# PagesThemeRequestThemeResponsiveMobileComponentsLook

Theme-wide typography, spacing, media and motion for every block (see look.ts).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title_size** | **int** | Title size (px) | [optional] 
**title_weight** | **str** | Title weight | [optional] 
**title_case** | **str** | Title case | [optional] 
**title_tracking** | **str** | Title letter spacing | [optional] 
**text_size** | **int** | Text size (px) | [optional] 
**text_weight** | **str** | Text weight | [optional] 
**line_height** | **str** | Line height | [optional] 
**value_size** | **int** | Big number / price size (px) | [optional] 
**value_weight** | **str** | Big number / price weight | [optional] 
**item_padding** | **int** | Card / item padding (px) | [optional] 
**gap** | **int** | Gap between items (px) | [optional] 
**media_aspect** | **str** | Media aspect ratio | [optional] 
**media_fit** | **str** | Media fit | [optional] 
**max_width** | **int** | Max width (px) | [optional] 
**transition_ms** | **int** | Transition duration (ms) | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_look import PagesThemeRequestThemeResponsiveMobileComponentsLook

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsLook from a JSON string
pages_theme_request_theme_responsive_mobile_components_look_instance = PagesThemeRequestThemeResponsiveMobileComponentsLook.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsLook.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_look_dict = pages_theme_request_theme_responsive_mobile_components_look_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsLook from a dict
pages_theme_request_theme_responsive_mobile_components_look_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsLook.from_dict(pages_theme_request_theme_responsive_mobile_components_look_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


