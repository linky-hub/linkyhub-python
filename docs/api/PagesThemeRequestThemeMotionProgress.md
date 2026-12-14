# PagesThemeRequestThemeMotionProgress

Progress bar look: position, thickness, colours.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**position** | **str** |  | [optional] 
**thickness** | **int** | Bar height in px, 1 to 12. | [optional] 
**color** | **str** | Default: the theme accent. | [optional] 
**gradient_to** | **str** | Second colour: the bar is a gradient from color to this. | [optional] 
**track** | **str** | Colour behind the bar (the unfilled part). Default: none. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_progress import PagesThemeRequestThemeMotionProgress

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionProgress from a JSON string
pages_theme_request_theme_motion_progress_instance = PagesThemeRequestThemeMotionProgress.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionProgress.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_progress_dict = pages_theme_request_theme_motion_progress_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionProgress from a dict
pages_theme_request_theme_motion_progress_from_dict = PagesThemeRequestThemeMotionProgress.from_dict(pages_theme_request_theme_motion_progress_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


