# TemplatesSubmitRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**description** | **str** |  | 
**category** | **str** |  | 

## Example

```python
from linkyhub_api.models.templates_submit_request import TemplatesSubmitRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TemplatesSubmitRequest from a JSON string
templates_submit_request_instance = TemplatesSubmitRequest.from_json(json)
# print the JSON string representation of the object
print(TemplatesSubmitRequest.to_json())

# convert the object into a dict
templates_submit_request_dict = templates_submit_request_instance.to_dict()
# create an instance of TemplatesSubmitRequest from a dict
templates_submit_request_from_dict = TemplatesSubmitRequest.from_dict(templates_submit_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


