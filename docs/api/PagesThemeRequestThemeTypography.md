# PagesThemeRequestThemeTypography


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**heading_font** | **str** |  | [optional] 
**button_font** | **str** |  | [optional] 
**name_size** | **int** |  | [optional] 
**body_size** | **int** |  | [optional] 
**button_size** | **int** |  | [optional] 
**heading_weight** | **str** |  | [optional] 
**line_height** | **float** |  | [optional] 
**letter_spacing** | **float** |  | [optional] 
**heading_letter_spacing** | **float** |  | [optional] 
**custom_fonts** | [**List[PagesThemeRequestThemeTypographyCustomFontsInner]**](PagesThemeRequestThemeTypographyCustomFontsInner.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_typography import PagesThemeRequestThemeTypography

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeTypography from a JSON string
pages_theme_request_theme_typography_instance = PagesThemeRequestThemeTypography.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeTypography.to_json())

# convert the object into a dict
pages_theme_request_theme_typography_dict = pages_theme_request_theme_typography_instance.to_dict()
# create an instance of PagesThemeRequestThemeTypography from a dict
pages_theme_request_theme_typography_from_dict = PagesThemeRequestThemeTypography.from_dict(pages_theme_request_theme_typography_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


