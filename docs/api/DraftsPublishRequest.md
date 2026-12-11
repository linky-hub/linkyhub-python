# DraftsPublishRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**force** | **bool** | Publish even though the live page changed since the draft started. | [optional] 

## Example

```python
from linkyhub_api.models.drafts_publish_request import DraftsPublishRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsPublishRequest from a JSON string
drafts_publish_request_instance = DraftsPublishRequest.from_json(json)
# print the JSON string representation of the object
print(DraftsPublishRequest.to_json())

# convert the object into a dict
drafts_publish_request_dict = drafts_publish_request_instance.to_dict()
# create an instance of DraftsPublishRequest from a dict
drafts_publish_request_from_dict = DraftsPublishRequest.from_dict(drafts_publish_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


