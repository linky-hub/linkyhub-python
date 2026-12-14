# BlocksCreateRequestStyleLook

Typography, spacing, media and motion for this block; overrides theme components.look.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title_size** | **int** | Title size (px) | [optional] 
**title_weight** | **str** | Title weight | [optional] 
**title_case** | **str** | Title case | [optional] 
**title_tracking** | **str** | Title letter spacing | [optional] 
**text_size** | **int** | Text size (px) | [optional] 
**text_weight** | **str** | Text weight | [optional] 
**line_height** | **str** | Line height | [optional] 
**value_size** | **int** | Big number / price size (px) | [optional] 
**value_weight** | **str** | Big number / price weight | [optional] 
**item_padding** | **int** | Card / item padding (px) | [optional] 
**gap** | **int** | Gap between items (px) | [optional] 
**media_aspect** | **str** | Media aspect ratio | [optional] 
**media_fit** | **str** | Media fit | [optional] 
**max_width** | **int** | Max width (px) | [optional] 
**transition_ms** | **int** | Transition duration (ms) | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_look import BlocksCreateRequestStyleLook

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleLook from a JSON string
blocks_create_request_style_look_instance = BlocksCreateRequestStyleLook.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleLook.to_json())

# convert the object into a dict
blocks_create_request_style_look_dict = blocks_create_request_style_look_instance.to_dict()
# create an instance of BlocksCreateRequestStyleLook from a dict
blocks_create_request_style_look_from_dict = BlocksCreateRequestStyleLook.from_dict(blocks_create_request_style_look_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


