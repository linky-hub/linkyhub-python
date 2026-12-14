# PagesThemeRequestThemeResponsiveMobileTypography


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name_size** | **int** | Number in px, 14 to 72. | [optional] 
**body_size** | **int** | Number in px, 12 to 22. | [optional] 
**button_size** | **int** | Number in px, 12 to 22. | [optional] 
**line_height** | **float** | Number in × the font size (unitless), 1 to 2.2. | [optional] 
**letter_spacing** | **float** | Number in em, -0.05 to 0.3. | [optional] 
**heading_size** | **int** | Block titles and section headings (h2, h3). Absent &#x3D; each one&#39;s built-in size. | [optional] 
**bio_size** | **int** | Number in px, 11 to 24. | [optional] 
**caption_size** | **int** | Image and media captions. | [optional] 
**heading_weight** | **str** |  | [optional] 
**heading_letter_spacing** | **float** | Number in em, -0.05 to 0.3. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_typography import PagesThemeRequestThemeResponsiveMobileTypography

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileTypography from a JSON string
pages_theme_request_theme_responsive_mobile_typography_instance = PagesThemeRequestThemeResponsiveMobileTypography.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileTypography.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_typography_dict = pages_theme_request_theme_responsive_mobile_typography_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileTypography from a dict
pages_theme_request_theme_responsive_mobile_typography_from_dict = PagesThemeRequestThemeResponsiveMobileTypography.from_dict(pages_theme_request_theme_responsive_mobile_typography_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


