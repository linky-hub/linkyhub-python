# PagesThemeRequestThemeResponsiveMobileComponentsMedia

Theme-wide media loading for every video and image: placeholder, reveal, preload. Blocks (style.mediaLoad) and items (mediaLoad) override.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**placeholder** | **str** | Placeholder while loading: poster | blur | dominant | surface | skeleton | none | [optional] 
**reveal** | **str** | Reveal: fade | blur-to-sharp | scale-in | slide-up | wipe | dissolve | none | [optional] 
**duration** | **int** | Reveal duration (ms, 0 to 3000) | [optional] 
**easing** | **str** | Reveal easing: ease | ease-in | ease-out | ease-in-out | linear | spring | [optional] 
**delay** | **int** | Reveal delay (ms, 0 to 2000) | [optional] 
**background** | **str** | Background behind media | [optional] 
**preload** | **str** | Loading: eager | near | lazy | [optional] 
**near_margin** | **int** | Start loading this far before view (px, 0 to 2000) | [optional] 
**keep_last_frame** | **bool** | Paused video keeps its last frame (default true) | [optional] 
**poster_fit** | **str** | Poster fit: cover | contain | [optional] 
**srcset** | **str** | Responsive image sizes (srcset): off | on | [optional] 
**quality** | **int** | Image quality with responsive sizes (%, 30 to 100) | [optional] 
**priority** | **str** | Fetch priority: auto | high | low | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_media import PagesThemeRequestThemeResponsiveMobileComponentsMedia

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsMedia from a JSON string
pages_theme_request_theme_responsive_mobile_components_media_instance = PagesThemeRequestThemeResponsiveMobileComponentsMedia.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsMedia.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_media_dict = pages_theme_request_theme_responsive_mobile_components_media_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsMedia from a dict
pages_theme_request_theme_responsive_mobile_components_media_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsMedia.from_dict(pages_theme_request_theme_responsive_mobile_components_media_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


