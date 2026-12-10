# BlocksAudienceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**countries** | **List[str]** | ISO 3166 two-letter codes. | 
**devices** | **List[str]** |  | 

## Example

```python
from linkyhub_api.models.blocks_audience_request import BlocksAudienceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksAudienceRequest from a JSON string
blocks_audience_request_instance = BlocksAudienceRequest.from_json(json)
# print the JSON string representation of the object
print(BlocksAudienceRequest.to_json())

# convert the object into a dict
blocks_audience_request_dict = blocks_audience_request_instance.to_dict()
# create an instance of BlocksAudienceRequest from a dict
blocks_audience_request_from_dict = BlocksAudienceRequest.from_dict(blocks_audience_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


