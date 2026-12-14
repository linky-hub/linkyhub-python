# PagesThemeRequestThemeMotionSchemeToggle


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | [optional] 
**placement** | **str** |  | [optional] 
**style** | **str** | icon: sun/moon button; pill: text button; switch: a sliding switch. | [optional] 
**size** | **int** | px, 28 to 56 | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_scheme_toggle import PagesThemeRequestThemeMotionSchemeToggle

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionSchemeToggle from a JSON string
pages_theme_request_theme_motion_scheme_toggle_instance = PagesThemeRequestThemeMotionSchemeToggle.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionSchemeToggle.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_scheme_toggle_dict = pages_theme_request_theme_motion_scheme_toggle_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionSchemeToggle from a dict
pages_theme_request_theme_motion_scheme_toggle_from_dict = PagesThemeRequestThemeMotionSchemeToggle.from_dict(pages_theme_request_theme_motion_scheme_toggle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


