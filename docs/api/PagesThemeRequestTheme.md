# PagesThemeRequestTheme


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**background_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | 
**text_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | 
**button_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | 
**accent_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | 
**secondary_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | 
**font_family** | **str** |  | 
**font_source** | **str** |  | 
**typography** | [**PagesThemeRequestThemeTypography**](PagesThemeRequestThemeTypography.md) |  | [optional] 
**layout** | **str** |  | 
**button_style** | **str** |  | 
**button_radius** | **int** |  | 
**background_type** | **str** |  | 
**background_image_url** | **str** |  | [optional] 
**background_video_url** | **str** |  | [optional] 
**background_config** | **object** |  | [optional] 
**motion** | [**PagesThemeRequestThemeMotion**](PagesThemeRequestThemeMotion.md) |  | [optional] 
**responsive** | [**PagesThemeRequestThemeResponsive**](PagesThemeRequestThemeResponsive.md) |  | [optional] 
**components** | [**PagesThemeRequestThemeComponents**](PagesThemeRequestThemeComponents.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme import PagesThemeRequestTheme

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestTheme from a JSON string
pages_theme_request_theme_instance = PagesThemeRequestTheme.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestTheme.to_json())

# convert the object into a dict
pages_theme_request_theme_dict = pages_theme_request_theme_instance.to_dict()
# create an instance of PagesThemeRequestTheme from a dict
pages_theme_request_theme_from_dict = PagesThemeRequestTheme.from_dict(pages_theme_request_theme_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


