# BlocksCreateRequestStyleEffectsBlockInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**trigger** | **str** | Default depends on the kind (spin: hover, float: loop, blurIn: inView, spark: click). Pointer-follow kinds (tilt3d, magnet, spotlight) always follow the pointer. | [optional] 
**duration** | **int** | ms; default depends on the kind. | [optional] 
**delay** | **int** | ms | [optional] 
**intensity** | **float** | 1 is the default strength; for spin and flips it is the number of turns. | [optional] 
**easing** | **str** |  | [optional] 
**repeat** | **int** |  | [optional] 
**direction** | **str** | reverse spins counter-clockwise. | [optional] 
**color** | **str** | For glow, shine, beams, rings, sparks and text effects; default the theme accent. | [optional] 
**emoji** | **str** | emoji kind: what bursts out; default 🎉. | [optional] 
**separator** | **str** | rotatingWords: splits the text into the words that take turns; default ·. | [optional] 
**swap** | **str** | rotatingWords: how each word comes in; default fade. | [optional] 
**order** | **str** | rotatingWords: take turns in order or at random; default sequence. | [optional] 
**pause_on_hover** | **bool** | rotatingWords: hold the current word while the pointer is over it; default false. | [optional] 
**locale** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_effects_block_inner import BlocksCreateRequestStyleEffectsBlockInner

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleEffectsBlockInner from a JSON string
blocks_create_request_style_effects_block_inner_instance = BlocksCreateRequestStyleEffectsBlockInner.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleEffectsBlockInner.to_json())

# convert the object into a dict
blocks_create_request_style_effects_block_inner_dict = blocks_create_request_style_effects_block_inner_instance.to_dict()
# create an instance of BlocksCreateRequestStyleEffectsBlockInner from a dict
blocks_create_request_style_effects_block_inner_from_dict = BlocksCreateRequestStyleEffectsBlockInner.from_dict(blocks_create_request_style_effects_block_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


