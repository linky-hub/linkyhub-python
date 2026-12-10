# BlocksPasswordRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**password** | **str** |  | 

## Example

```python
from linkyhub_api.models.blocks_password_request import BlocksPasswordRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksPasswordRequest from a JSON string
blocks_password_request_instance = BlocksPasswordRequest.from_json(json)
# print the JSON string representation of the object
print(BlocksPasswordRequest.to_json())

# convert the object into a dict
blocks_password_request_dict = blocks_password_request_instance.to_dict()
# create an instance of BlocksPasswordRequest from a dict
blocks_password_request_from_dict = BlocksPasswordRequest.from_dict(blocks_password_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


