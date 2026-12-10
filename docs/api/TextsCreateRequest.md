# TextsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **str** |  | 

## Example

```python
from linkyhub_api.models.texts_create_request import TextsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TextsCreateRequest from a JSON string
texts_create_request_instance = TextsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(TextsCreateRequest.to_json())

# convert the object into a dict
texts_create_request_dict = texts_create_request_instance.to_dict()
# create an instance of TextsCreateRequest from a dict
texts_create_request_from_dict = TextsCreateRequest.from_dict(texts_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


