# BlocksCreateRequestStyleAnimationOptions

Timing for animation: durationMs, delayMs, repeat, intensity.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**duration_ms** | **int** | In ms, 100 to 10000. Default per animation (entrances 500-600, loops 2000-2800). | [optional] 
**delay_ms** | **int** | In ms before it starts, 0 to 10000. Default 0. | [optional] 
**repeat** | **int** |  | [optional] 
**intensity** | **float** | Distance/size multiplier, 0.25 to 3. Default 1. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_animation_options import BlocksCreateRequestStyleAnimationOptions

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleAnimationOptions from a JSON string
blocks_create_request_style_animation_options_instance = BlocksCreateRequestStyleAnimationOptions.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleAnimationOptions.to_json())

# convert the object into a dict
blocks_create_request_style_animation_options_dict = blocks_create_request_style_animation_options_instance.to_dict()
# create an instance of BlocksCreateRequestStyleAnimationOptions from a dict
blocks_create_request_style_animation_options_from_dict = BlocksCreateRequestStyleAnimationOptions.from_dict(blocks_create_request_style_animation_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


