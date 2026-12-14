# PagesThemeRequestThemeTypography


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**heading_font** | **str** |  | [optional] 
**button_font** | **str** |  | [optional] 
**name_size** | **int** | Number in px, 14 to 72. | [optional] 
**body_size** | **int** | Number in px, 12 to 22. | [optional] 
**button_size** | **int** | Number in px, 12 to 22. | [optional] 
**heading_size** | **int** | Block titles and section headings (h2, h3). Absent &#x3D; each one&#39;s built-in size. | [optional] 
**bio_size** | **int** | Number in px, 11 to 24. | [optional] 
**caption_size** | **int** | Image and media captions. | [optional] 
**heading_weight** | **str** |  | [optional] 
**body_weight** | **str** |  | [optional] 
**name_weight** | **str** |  | [optional] 
**button_weight** | **str** | Link buttons. | [optional] 
**name_case** | **str** |  | [optional] 
**heading_case** | **str** |  | [optional] 
**text_wrap** | **str** | balance evens out heading lines; pretty avoids a lone last word in paragraphs. Absent &#x3D; auto. | [optional] 
**line_height** | **float** | Number in × the font size (unitless), 1 to 2.2. | [optional] 
**letter_spacing** | **float** | Number in em, -0.05 to 0.3. | [optional] 
**heading_letter_spacing** | **float** | Number in em, -0.05 to 0.3. | [optional] 
**custom_fonts** | [**List[PagesThemeRequestThemeTypographyCustomFontsInner]**](PagesThemeRequestThemeTypographyCustomFontsInner.md) | Uploaded fonts; several files may share a family (one per weight/style). | [optional] 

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


