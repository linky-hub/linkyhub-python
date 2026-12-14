# PagesThemeRequestThemeResponsiveMobileComponentsSpacing


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block_gap** | **int** | Gap between blocks (px, 0 to 96) | [optional] 
**section_padding** | **int** | Section padding (px, 0 to 128) | [optional] 
**card_padding** | **int** | Card padding (px, 0 to 64) | [optional] 
**inner_gap** | **int** | Gap inside blocks (px, 0 to 48) | [optional] 
**max_width** | **int** | Content max width (px, 320 to 1600) | [optional] 
**align** | **str** | Default alignment | [optional] 
**page_padding_x** | **int** | Page side padding (px, 0 to 64) | [optional] 
**page_padding_top** | **int** | Page top padding (px, 0 to 200) | [optional] 
**page_padding_bottom** | **int** | Page bottom padding (px, 0 to 200) | [optional] 
**content_align_v** | **str** | Short pages sit | [optional] 
**bottom_zone_gap** | **int** | Space above the bottom blocks (px, 0 to 160) | [optional] 
**bottom_zone_item_gap** | **int** | Gap between the bottom blocks (px, 0 to 48) | [optional] 
**corner_inset** | **int** | Corner blocks: distance from the edge (px, 0 to 48) | [optional] 
**corner_gap** | **int** | Corner blocks: gap between them (px, 0 to 24) | [optional] 
**corner_anchor** | **str** | Corner blocks line up with | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_spacing import PagesThemeRequestThemeResponsiveMobileComponentsSpacing

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsSpacing from a JSON string
pages_theme_request_theme_responsive_mobile_components_spacing_instance = PagesThemeRequestThemeResponsiveMobileComponentsSpacing.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsSpacing.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_spacing_dict = pages_theme_request_theme_responsive_mobile_components_spacing_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsSpacing from a dict
pages_theme_request_theme_responsive_mobile_components_spacing_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsSpacing.from_dict(pages_theme_request_theme_responsive_mobile_components_spacing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


