# PagesPlanRequestBlocksInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | Stable name, unique on the page; how apply matches blocks. | 
**type** | **str** | A block type, e.g. LINK; GET /block-types lists them. | 
**settings** | **object** | The type’s settings. Omitted keeps an existing block’s settings (defaults for a new one); a setting set to null is cleared (back to its default). | [optional] 
**style** | [**PagesPlanRequestBlocksInnerStyle**](PagesPlanRequestBlocksInnerStyle.md) |  | [optional] 
**visible** | **bool** | Default true for a new block; omitted keeps an existing block’s visibility. | [optional] 
**responsive** | [**PagesPlanRequestBlocksInnerResponsive**](PagesPlanRequestBlocksInnerResponsive.md) |  | [optional] 
**translations** | **Dict[str, object]** | By language: this block’s translation override. Omitted keeps the stored translations. | [optional] 

## Example

```python
from linkyhub_api.models.pages_plan_request_blocks_inner import PagesPlanRequestBlocksInner

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequestBlocksInner from a JSON string
pages_plan_request_blocks_inner_instance = PagesPlanRequestBlocksInner.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequestBlocksInner.to_json())

# convert the object into a dict
pages_plan_request_blocks_inner_dict = pages_plan_request_blocks_inner_instance.to_dict()
# create an instance of PagesPlanRequestBlocksInner from a dict
pages_plan_request_blocks_inner_from_dict = PagesPlanRequestBlocksInner.from_dict(pages_plan_request_blocks_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


