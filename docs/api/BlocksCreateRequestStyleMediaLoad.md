# BlocksCreateRequestStyleMediaLoad

How this block’s videos and images appear while loading; overrides theme components.media.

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
from linkyhub_api.models.blocks_create_request_style_media_load import BlocksCreateRequestStyleMediaLoad

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleMediaLoad from a JSON string
blocks_create_request_style_media_load_instance = BlocksCreateRequestStyleMediaLoad.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleMediaLoad.to_json())

# convert the object into a dict
blocks_create_request_style_media_load_dict = blocks_create_request_style_media_load_instance.to_dict()
# create an instance of BlocksCreateRequestStyleMediaLoad from a dict
blocks_create_request_style_media_load_from_dict = BlocksCreateRequestStyleMediaLoad.from_dict(blocks_create_request_style_media_load_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


