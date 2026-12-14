# PagesThemeRequestThemeResponsiveMobileComponentsSurfaces


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**corners** | **str** | Corners | [optional] 
**roundness** | **int** | Corner roundness (px, 0 to 48) | [optional] 
**card_bg** | **str** | Card background | [optional] 
**card_border** | **str** | Card border | [optional] 
**card_border_width** | **int** | Card border width (px, 0 to 8) | [optional] 
**card_radius** | **int** | Card radius (px, 0 to 48) | [optional] 
**card_shadow** | **str** | Card shadow | [optional] 
**card_blur** | **int** | Card glass blur (px, 0 to 40) | [optional] 
**outline_color** | **str** | Outline base colour (cards, tiles, chips; default the text colour) | [optional] 
**outline_strength** | **str** | Outline strength (% of built-in; keeps weak/normal/hover steps) | [optional] 
**tint_bg** | **str** | Tint base colour (tiles, rows, placeholders; default the text colour) | [optional] 
**tint_strength** | **str** | Tint strength (% of built-in; keeps the steps) | [optional] 
**float_shadow** | **str** | Floating element shadow (buttons, popovers) | [optional] 
**shadow_color** | **str** | Shadow colour (every shadow preset) | [optional] 
**shadow_strength** | **int** | Shadow strength (%, 0 to 200) | [optional] 
**scrim_bg** | **str** | Scrim on media (labels, overlays) | [optional] 
**scrim_text** | **str** | Text on scrim | [optional] 
**media_bg** | **str** | Media letterbox background | [optional] 
**divider_color** | **str** | Divider colour | [optional] 
**divider_width** | **int** | Divider width (px, 0 to 8) | [optional] 
**divider_style** | **str** | Divider style | [optional] 
**chip_bg** | **str** | Badge/chip background | [optional] 
**chip_text** | **str** | Badge/chip text | [optional] 
**chip_active_bg** | **str** | Selected chip background | [optional] 
**chip_active_text** | **str** | Selected chip text | [optional] 
**chip_radius** | **int** | Chip radius (px, 0 to 40) | [optional] 
**tooltip_bg** | **str** | Tooltip background | [optional] 
**tooltip_text** | **str** | Tooltip text | [optional] 
**tooltip_radius** | **int** | Tooltip radius (px, 0 to 24) | [optional] 
**overlay** | **str** | Modal overlay | [optional] 
**overlay_blur** | **int** | Modal overlay blur (px, 0 to 40) | [optional] 
**lightbox_bg** | **str** | Full-screen image backdrop (unset &#x3D; modal overlay) | [optional] 
**lightbox_blur** | **int** | Full-screen image backdrop blur (px, 0 to 24) | [optional] 
**modal_bg** | **str** | Modal background | [optional] 
**modal_text** | **str** | Modal text | [optional] 
**modal_radius** | **int** | Modal radius (px, 0 to 48) | [optional] 
**modal_animation** | **str** | Modal entrance | [optional] 
**modal_ms** | **int** | Modal entrance duration (ms, 0 to 800) | [optional] 
**toast_bg** | **str** | Toast background | [optional] 
**toast_text** | **str** | Toast text | [optional] 
**toast_radius** | **int** | Toast radius (px, 0 to 32) | [optional] 
**toast_position** | **str** | Toast position | [optional] 
**toast_offset** | **int** | Toast distance from the screen edge (px, 0 to 96) | [optional] 
**toast_duration_ms** | **int** | Toast shows for (ms, 1000 to 15000) | [optional] 
**toast_error_bg** | **str** | Error toast background (unset &#x3D; the error colour) | [optional] 
**toast_error_text** | **str** | Error toast text | [optional] 
**skeleton_base** | **str** | Loading shimmer base | [optional] 
**skeleton_shine** | **str** | Loading shimmer shine | [optional] 
**skeleton_radius** | **int** | Loading shimmer radius (px, 0 to 32) | [optional] 
**skeleton_style** | **str** | Loading placeholder animation | [optional] 
**skeleton_ms** | **int** | Loading placeholder cycle (ms, 600 to 4000) | [optional] 
**card_hover** | **str** | Card hover | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_surfaces import PagesThemeRequestThemeResponsiveMobileComponentsSurfaces

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsSurfaces from a JSON string
pages_theme_request_theme_responsive_mobile_components_surfaces_instance = PagesThemeRequestThemeResponsiveMobileComponentsSurfaces.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsSurfaces.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_surfaces_dict = pages_theme_request_theme_responsive_mobile_components_surfaces_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsSurfaces from a dict
pages_theme_request_theme_responsive_mobile_components_surfaces_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsSurfaces.from_dict(pages_theme_request_theme_responsive_mobile_components_surfaces_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


