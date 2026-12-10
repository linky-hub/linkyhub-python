# BlocksMoveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**before_id** | **str** | The block that should come before it (null: first). | [optional] 
**after_id** | **str** | The block that should come after it (null: last). | [optional] 

## Example

```python
from linkyhub_api.models.blocks_move_request import BlocksMoveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksMoveRequest from a JSON string
blocks_move_request_instance = BlocksMoveRequest.from_json(json)
# print the JSON string representation of the object
print(BlocksMoveRequest.to_json())

# convert the object into a dict
blocks_move_request_dict = blocks_move_request_instance.to_dict()
# create an instance of BlocksMoveRequest from a dict
blocks_move_request_from_dict = BlocksMoveRequest.from_dict(blocks_move_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


