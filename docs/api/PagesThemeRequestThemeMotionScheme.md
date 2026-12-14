# PagesThemeRequestThemeMotionScheme

Light/dark: the default, the visitor switch (placement, style, size) and how long a choice is remembered.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default** | **str** | What a first-time visitor sees; system follows their device. | [optional] 
**toggle** | [**PagesThemeRequestThemeMotionSchemeToggle**](PagesThemeRequestThemeMotionSchemeToggle.md) |  | [optional] 
**remember** | **str** | How long the visitor&#39;s choice is kept on their device. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_scheme import PagesThemeRequestThemeMotionScheme

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionScheme from a JSON string
pages_theme_request_theme_motion_scheme_instance = PagesThemeRequestThemeMotionScheme.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionScheme.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_scheme_dict = pages_theme_request_theme_motion_scheme_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionScheme from a dict
pages_theme_request_theme_motion_scheme_from_dict = PagesThemeRequestThemeMotionScheme.from_dict(pages_theme_request_theme_motion_scheme_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


