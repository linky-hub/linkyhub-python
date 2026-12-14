# PagesThemeRequestThemeResponsiveMobile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**background_type** | **str** |  | [optional] 
**background_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**background_image_url** | **str** |  | [optional] 
**background_video_url** | **str** |  | [optional] 
**background_config** | **object** |  | [optional] 
**typography** | [**PagesThemeRequestThemeResponsiveMobileTypography**](PagesThemeRequestThemeResponsiveMobileTypography.md) |  | [optional] 
**max_width** | **int** | Content column width in px. | [optional] 
**components** | [**PagesThemeRequestThemeResponsiveMobileComponents**](PagesThemeRequestThemeResponsiveMobileComponents.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile import PagesThemeRequestThemeResponsiveMobile

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobile from a JSON string
pages_theme_request_theme_responsive_mobile_instance = PagesThemeRequestThemeResponsiveMobile.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobile.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_dict = pages_theme_request_theme_responsive_mobile_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobile from a dict
pages_theme_request_theme_responsive_mobile_from_dict = PagesThemeRequestThemeResponsiveMobile.from_dict(pages_theme_request_theme_responsive_mobile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


