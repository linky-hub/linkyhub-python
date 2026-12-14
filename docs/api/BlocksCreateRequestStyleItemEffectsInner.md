# BlocksCreateRequestStyleItemEffectsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**item** | **int** | Which item, counting from 1 (the first link, card, image…). | 
**effects** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_item_effects_inner import BlocksCreateRequestStyleItemEffectsInner

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleItemEffectsInner from a JSON string
blocks_create_request_style_item_effects_inner_instance = BlocksCreateRequestStyleItemEffectsInner.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleItemEffectsInner.to_json())

# convert the object into a dict
blocks_create_request_style_item_effects_inner_dict = blocks_create_request_style_item_effects_inner_instance.to_dict()
# create an instance of BlocksCreateRequestStyleItemEffectsInner from a dict
blocks_create_request_style_item_effects_inner_from_dict = BlocksCreateRequestStyleItemEffectsInner.from_dict(blocks_create_request_style_item_effects_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


