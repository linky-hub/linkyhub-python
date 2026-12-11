# PagesPlanRequestTheme

The whole theme, as GET /theme-schema describes it. Omitted leaves the theme alone; null on a field resets it to the default.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**background_color** | **str** |  | 
**text_color** | **str** |  | 
**button_color** | **str** |  | 
**accent_color** | **str** |  | 
**secondary_color** | **str** |  | 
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
from linkyhub_api.models.pages_plan_request_theme import PagesPlanRequestTheme

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequestTheme from a JSON string
pages_plan_request_theme_instance = PagesPlanRequestTheme.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequestTheme.to_json())

# convert the object into a dict
pages_plan_request_theme_dict = pages_plan_request_theme_instance.to_dict()
# create an instance of PagesPlanRequestTheme from a dict
pages_plan_request_theme_from_dict = PagesPlanRequestTheme.from_dict(pages_plan_request_theme_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


