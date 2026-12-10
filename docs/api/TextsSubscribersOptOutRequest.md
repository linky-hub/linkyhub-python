# TextsSubscribersOptOutRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**phone** | **str** | As listed, in E.164. | 

## Example

```python
from linkyhub_api.models.texts_subscribers_opt_out_request import TextsSubscribersOptOutRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TextsSubscribersOptOutRequest from a JSON string
texts_subscribers_opt_out_request_instance = TextsSubscribersOptOutRequest.from_json(json)
# print the JSON string representation of the object
print(TextsSubscribersOptOutRequest.to_json())

# convert the object into a dict
texts_subscribers_opt_out_request_dict = texts_subscribers_opt_out_request_instance.to_dict()
# create an instance of TextsSubscribersOptOutRequest from a dict
texts_subscribers_opt_out_request_from_dict = TextsSubscribersOptOutRequest.from_dict(texts_subscribers_opt_out_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


