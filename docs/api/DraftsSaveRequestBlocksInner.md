# DraftsSaveRequestBlocksInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | An existing block id to keep (with its clicks and product); omit for a new block. | [optional] 
**key** | **str** | Stable name from a page spec; unique per page. | [optional] 
**type** | **str** |  | 
**settings** | **object** |  | [optional] 
**style** | [**DraftsSaveRequestBlocksInnerStyle**](DraftsSaveRequestBlocksInnerStyle.md) |  | [optional] 
**hidden** | **bool** |  | [optional] 
**locales** | **Dict[str, object]** | By language: this block’s translation override (text, swapped media, list items, _hidden). Omitted keeps what the live page has. | [optional] 

## Example

```python
from linkyhub_api.models.drafts_save_request_blocks_inner import DraftsSaveRequestBlocksInner

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequestBlocksInner from a JSON string
drafts_save_request_blocks_inner_instance = DraftsSaveRequestBlocksInner.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequestBlocksInner.to_json())

# convert the object into a dict
drafts_save_request_blocks_inner_dict = drafts_save_request_blocks_inner_instance.to_dict()
# create an instance of DraftsSaveRequestBlocksInner from a dict
drafts_save_request_blocks_inner_from_dict = DraftsSaveRequestBlocksInner.from_dict(drafts_save_request_blocks_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


