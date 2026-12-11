# BlocksStyleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**style** | [**DraftsSaveRequestBlocksInnerStyle**](DraftsSaveRequestBlocksInnerStyle.md) |  | 

## Example

```python
from linkyhub_api.models.blocks_style_request import BlocksStyleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksStyleRequest from a JSON string
blocks_style_request_instance = BlocksStyleRequest.from_json(json)
# print the JSON string representation of the object
print(BlocksStyleRequest.to_json())

# convert the object into a dict
blocks_style_request_dict = blocks_style_request_instance.to_dict()
# create an instance of BlocksStyleRequest from a dict
blocks_style_request_from_dict = BlocksStyleRequest.from_dict(blocks_style_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


