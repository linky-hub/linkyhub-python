# DraftsSaveRequestBlocksInnerStyle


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
from linkyhub_api.models.drafts_save_request_blocks_inner_style import DraftsSaveRequestBlocksInnerStyle

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequestBlocksInnerStyle from a JSON string
drafts_save_request_blocks_inner_style_instance = DraftsSaveRequestBlocksInnerStyle.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequestBlocksInnerStyle.to_json())

# convert the object into a dict
drafts_save_request_blocks_inner_style_dict = drafts_save_request_blocks_inner_style_instance.to_dict()
# create an instance of DraftsSaveRequestBlocksInnerStyle from a dict
drafts_save_request_blocks_inner_style_from_dict = DraftsSaveRequestBlocksInnerStyle.from_dict(drafts_save_request_blocks_inner_style_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


