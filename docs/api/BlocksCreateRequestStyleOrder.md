# BlocksCreateRequestStyleOrder

Position among the page’s top-level blocks per device, -50 to 50 (lower comes first; unset blocks are 0, in document order). Does not move blocks inside a section, tabs or a link tile group.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mobile** | **int** |  | [optional] 
**desktop** | **int** |  | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_order import BlocksCreateRequestStyleOrder

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleOrder from a JSON string
blocks_create_request_style_order_instance = BlocksCreateRequestStyleOrder.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleOrder.to_json())

# convert the object into a dict
blocks_create_request_style_order_dict = blocks_create_request_style_order_instance.to_dict()
# create an instance of BlocksCreateRequestStyleOrder from a dict
blocks_create_request_style_order_from_dict = BlocksCreateRequestStyleOrder.from_dict(blocks_create_request_style_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


