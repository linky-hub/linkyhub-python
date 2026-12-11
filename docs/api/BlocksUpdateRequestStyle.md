# BlocksUpdateRequestStyle

Look overrides for any block type; null clears them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text_color** | **str** |  | [optional] 
**background_color** | **str** | Fills the block wrapper. | [optional] 
**button_color** | **str** | Overrides the theme button colour inside this block. | [optional] 
**accent_color** | **str** |  | [optional] 
**border_color** | **str** |  | [optional] 
**radius** | **int** | Corner radius in px, for the wrapper and the buttons in it. | [optional] 
**padding** | **int** | Inner padding in px. | [optional] 
**font_family** | **str** |  | [optional] 
**align** | **str** | Content alignment; overrides the theme default (components.spacing.align). | [optional] 
**animation** | **str** |  | [optional] 
**device** | **str** | Show the block only on this device (CSS, breakpoint 768px). Absent &#x3D; both. | [optional] 
**responsive** | [**BlocksCreateRequestStyleResponsive**](BlocksCreateRequestStyleResponsive.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.blocks_update_request_style import BlocksUpdateRequestStyle

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksUpdateRequestStyle from a JSON string
blocks_update_request_style_instance = BlocksUpdateRequestStyle.from_json(json)
# print the JSON string representation of the object
print(BlocksUpdateRequestStyle.to_json())

# convert the object into a dict
blocks_update_request_style_dict = blocks_update_request_style_instance.to_dict()
# create an instance of BlocksUpdateRequestStyle from a dict
blocks_update_request_style_from_dict = BlocksUpdateRequestStyle.from_dict(blocks_update_request_style_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


