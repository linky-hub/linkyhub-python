# BlocksUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | **object** | The full settings; checked against the block type’s schema. | [optional] 
**hidden** | **bool** |  | [optional] 
**style** | [**BlocksUpdateRequestStyle**](BlocksUpdateRequestStyle.md) |  | [optional] 
**visible_from** | **datetime** |  | [optional] 
**visible_until** | **datetime** |  | [optional] 
**dry_run** | **bool** | Validate the settings only; changes nothing. | [optional] 
**allow_empty** | **bool** | Allow emptying the type’s required content (see blocks.create). | [optional] 

## Example

```python
from linkyhub_api.models.blocks_update_request import BlocksUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksUpdateRequest from a JSON string
blocks_update_request_instance = BlocksUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(BlocksUpdateRequest.to_json())

# convert the object into a dict
blocks_update_request_dict = blocks_update_request_instance.to_dict()
# create an instance of BlocksUpdateRequest from a dict
blocks_update_request_from_dict = BlocksUpdateRequest.from_dict(blocks_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


