# PagesThemeRequestThemeMotionIntroStyle

Intro look: background, logo size/shape, name size, entrance, exit, tagline.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**background** | **str** | Default: the page background. | [optional] 
**logo_size** | **int** | px, 48 to 240 | [optional] 
**logo_shape** | **str** |  | [optional] 
**name_size** | **int** | px, 18 to 96 | [optional] 
**entrance** | **str** |  | [optional] 
**exit** | **str** |  | [optional] 
**exit_ms** | **int** | ms, 150 to 1500 | [optional] 
**tagline** | **str** | A line under the logo or name. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_intro_style import PagesThemeRequestThemeMotionIntroStyle

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionIntroStyle from a JSON string
pages_theme_request_theme_motion_intro_style_instance = PagesThemeRequestThemeMotionIntroStyle.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionIntroStyle.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_intro_style_dict = pages_theme_request_theme_motion_intro_style_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionIntroStyle from a dict
pages_theme_request_theme_motion_intro_style_from_dict = PagesThemeRequestThemeMotionIntroStyle.from_dict(pages_theme_request_theme_motion_intro_style_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


