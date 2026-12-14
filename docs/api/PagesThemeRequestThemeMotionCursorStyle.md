# PagesThemeRequestThemeMotionCursorStyle

Custom cursor look: size, colour, ring border, smoothing, blend, hover growth.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**size** | **int** | In px. Default per cursor: dot 10, ring 32, glow 160, emoji 24. | [optional] 
**color** | **str** | Default: the theme accent. | [optional] 
**border_width** | **int** | Ring border, px. | [optional] 
**smoothing** | **float** | How far the ring/glow lags behind the pointer, 0 (none) to 0.9. Dot never lags. | [optional] 
**blend_mode** | **str** | difference inverts what is underneath. | [optional] 
**hover_scale** | **float** | Grows by this much over links and buttons, 1 to 3. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_cursor_style import PagesThemeRequestThemeMotionCursorStyle

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionCursorStyle from a JSON string
pages_theme_request_theme_motion_cursor_style_instance = PagesThemeRequestThemeMotionCursorStyle.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionCursorStyle.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_cursor_style_dict = pages_theme_request_theme_motion_cursor_style_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionCursorStyle from a dict
pages_theme_request_theme_motion_cursor_style_from_dict = PagesThemeRequestThemeMotionCursorStyle.from_dict(pages_theme_request_theme_motion_cursor_style_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


