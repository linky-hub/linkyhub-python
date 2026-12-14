# PagesThemeRequestThemeMotionRevealAnyOf


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**style** | **str** | How blocks enter: fade, slide from a side (up &#x3D; rises into place), zoom or blur. | [optional] 
**distance_px** | **int** | Slide distance in px, 0 to 120. Default by level: 10 (subtle), 28 (full). | [optional] 
**duration_ms** | **int** | In ms, 100 to 2000. Default by level: 380 (subtle), 650 (full). | [optional] 
**easing** | **str** |  | [optional] 
**stagger_ms** | **int** | Delay between blocks that enter together, ms. | [optional] 
**threshold_pct** | **int** | How far (% of the screen height) a block must be inside the view before it enters. | [optional] 
**once** | **bool** | false: blocks hide again when scrolled out and re-enter. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion_reveal_any_of import PagesThemeRequestThemeMotionRevealAnyOf

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionRevealAnyOf from a JSON string
pages_theme_request_theme_motion_reveal_any_of_instance = PagesThemeRequestThemeMotionRevealAnyOf.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionRevealAnyOf.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_reveal_any_of_dict = pages_theme_request_theme_motion_reveal_any_of_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionRevealAnyOf from a dict
pages_theme_request_theme_motion_reveal_any_of_from_dict = PagesThemeRequestThemeMotionRevealAnyOf.from_dict(pages_theme_request_theme_motion_reveal_any_of_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


