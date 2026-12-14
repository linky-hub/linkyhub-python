# PagesThemeRequestThemeTypographyCustomFontsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**family** | **str** |  | 
**url** | **str** |  | 
**weight** | **int** | The weight this file is (100 to 900). Upload several files with the same family for regular, bold… Absent &#x3D; 400. | [optional] 
**style** | **str** | Absent &#x3D; normal. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_typography_custom_fonts_inner import PagesThemeRequestThemeTypographyCustomFontsInner

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeTypographyCustomFontsInner from a JSON string
pages_theme_request_theme_typography_custom_fonts_inner_instance = PagesThemeRequestThemeTypographyCustomFontsInner.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeTypographyCustomFontsInner.to_json())

# convert the object into a dict
pages_theme_request_theme_typography_custom_fonts_inner_dict = pages_theme_request_theme_typography_custom_fonts_inner_instance.to_dict()
# create an instance of PagesThemeRequestThemeTypographyCustomFontsInner from a dict
pages_theme_request_theme_typography_custom_fonts_inner_from_dict = PagesThemeRequestThemeTypographyCustomFontsInner.from_dict(pages_theme_request_theme_typography_custom_fonts_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


