# BlocksCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | A block type, e.g. LINK, TEXT, PRODUCT. | 
**after_block_id** | **str** |  | [optional] 
**settings** | **object** | Checked against the block type’s schema. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request import BlocksCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequest from a JSON string
blocks_create_request_instance = BlocksCreateRequest.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequest.to_json())

# convert the object into a dict
blocks_create_request_dict = blocks_create_request_instance.to_dict()
# create an instance of BlocksCreateRequest from a dict
blocks_create_request_from_dict = BlocksCreateRequest.from_dict(blocks_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


