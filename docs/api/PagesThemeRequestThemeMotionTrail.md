# PagesThemeRequestThemeMotionTrail

Cursor trail look: dot size, colour, count, spacing.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**size** | **int** | px, 2 to 40 | [optional] 
**color** | **str** | Default: the theme accent. | [optional] 
**count** | **int** | Most dots on screen at once. | [optional] 
**spacing_ms** | **int** | Minimum time between dots. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_trail import PagesThemeRequestThemeMotionTrail

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionTrail from a JSON string
pages_theme_request_theme_motion_trail_instance = PagesThemeRequestThemeMotionTrail.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionTrail.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_trail_dict = pages_theme_request_theme_motion_trail_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionTrail from a dict
pages_theme_request_theme_motion_trail_from_dict = PagesThemeRequestThemeMotionTrail.from_dict(pages_theme_request_theme_motion_trail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


