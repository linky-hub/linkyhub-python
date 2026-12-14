# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard

The generated share image.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**layout** | **str** | Card layout. Default left (avatar beside the name). | [optional] 
**avatar_shape** | **str** | Default circle. | [optional] 
**show_avatar** | **bool** | Default true. | [optional] 
**show_tagline** | **bool** | Default true. | [optional] 
**tagline** | **str** | Line under the name. Default: first line of the bio. | [optional] 
**title_size** | **int** | Name size in px. Default 68. | [optional] 
**overlay** | **float** | Darkening over the background, 0–1. Default 0. | [optional] 
**custom_image** | **str** | An uploaded share image (Page.ogImageUrl): normalize re-renders it as a 1200×630 PNG so WhatsApp, LinkedIn and iMessage accept it; direct links the upload as is. Default normalize. | [optional] 
**image_fit** | **str** | normalize: crop to fill (cover) or fit inside on the page background (contain). Default cover. | [optional] 
**focal_x** | **int** | Horizontal focal point (%) kept when a picture is cropped to fill (uploaded share image, background, cover). Default 50. | [optional] 
**focal_y** | **int** | Vertical focal point (%). Default 50. | [optional] 
**template** | **str** | classic: avatar and name; cover: the background or avatar full bleed with the name over it; miniPage: a phone-style list of the first links; featured: the first product or link image beside the name. Default classic. | [optional] 
**buttons** | **int** | Link pills drawn on the card (miniPage defaults to 3, others 0). | [optional] 
**tagline_lines** | **int** | Tagline lines before an ellipsis. Unset &#x3D; no limit. | [optional] 
**safe_area** | **int** | Padding (px) around the content. Default 80. | [optional] 
**square_safe** | **bool** | Keep content inside the central 630×630 so square crops (WhatsApp, iMessage) show all of it. Default false. | [optional] 
**square_variant** | **bool** | Also link a 1200×1200 square image (first for the small X card). Default false. | [optional] 
**block_pages** | **str** | Share links per block (/{username}/s/{blockId}) with their own preview card. Default off. | [optional] 
**show_price** | **bool** | Block share cards show the product price. Default true. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_share_card import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_share_card_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_share_card_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_share_card_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_share_card_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsShareCard.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_share_card_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


