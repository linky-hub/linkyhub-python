# PagesThemeRequestThemeResponsiveMobileComponentsButtons


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**primary_bg** | **str** | Primary background | [optional] 
**primary_text** | **str** | Primary text | [optional] 
**primary_border** | **str** | Primary border | [optional] 
**border_width** | **int** | Border width (px, 0 to 6) | [optional] 
**radius** | **int** | Radius (px, 0 to 40) | [optional] 
**padding_y** | **int** | Padding (vertical) (px, 0 to 32) | [optional] 
**padding_x** | **int** | Padding (horizontal) (px, 0 to 48) | [optional] 
**link_padding** | **str** | Link blocks use this padding | [optional] 
**shadow** | **str** | Shadow | [optional] 
**weight** | **str** | Weight | [optional] 
**text_case** | **str** | Text case | [optional] 
**secondary_bg** | **str** | Secondary background | [optional] 
**secondary_text** | **str** | Secondary text | [optional] 
**secondary_border** | **str** | Secondary border | [optional] 
**ghost_text** | **str** | Ghost text | [optional] 
**auto_text** | **str** | Primary text auto-contrast (black or white, whichever reads best on the button colour; overrides Primary text) | [optional] 
**hover** | **str** | Hover | [optional] 
**hover_amount** | **int** | Hover amount (%, 0 to 30) | [optional] 
**hover_bg** | **str** | Primary background on hover | [optional] 
**hover_text** | **str** | Primary text on hover | [optional] 
**link_hover** | **str** | Link blocks use this hover/press too | [optional] 
**feedback_style** | **str** | Link \&quot;Copied\&quot; feedback | [optional] 
**press_scale** | **int** | Size while pressed (%, 90 to 100) | [optional] 
**transition_ms** | **int** | Hover/press transition (ms, 0 to 600) | [optional] 
**transition_ease** | **str** | Hover/press easing | [optional] 
**loading_style** | **str** | While submitting | [optional] 
**font_size** | **int** | Text size (px, 11 to 22) | [optional] 
**gap** | **int** | Gap between icon and text (px, 0 to 24) | [optional] 
**secondary_border_width** | **int** | Secondary border width (px, 0 to 6) | [optional] 
**ghost_hover_tint** | **int** | Ghost hover tint (%, 0 to 30) | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_buttons import PagesThemeRequestThemeResponsiveMobileComponentsButtons

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsButtons from a JSON string
pages_theme_request_theme_responsive_mobile_components_buttons_instance = PagesThemeRequestThemeResponsiveMobileComponentsButtons.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsButtons.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_buttons_dict = pages_theme_request_theme_responsive_mobile_components_buttons_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsButtons from a dict
pages_theme_request_theme_responsive_mobile_components_buttons_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsButtons.from_dict(pages_theme_request_theme_responsive_mobile_components_buttons_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


