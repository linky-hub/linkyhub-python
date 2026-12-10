# TextsSubscribersCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**phone** | **str** |  | 
**consent_text** | **str** |  | 

## Example

```python
from linkyhub_api.models.texts_subscribers_create_request import TextsSubscribersCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TextsSubscribersCreateRequest from a JSON string
texts_subscribers_create_request_instance = TextsSubscribersCreateRequest.from_json(json)
# print the JSON string representation of the object
print(TextsSubscribersCreateRequest.to_json())

# convert the object into a dict
texts_subscribers_create_request_dict = texts_subscribers_create_request_instance.to_dict()
# create an instance of TextsSubscribersCreateRequest from a dict
texts_subscribers_create_request_from_dict = TextsSubscribersCreateRequest.from_dict(texts_subscribers_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


