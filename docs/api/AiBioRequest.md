# AiBioRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**industry** | **str** |  | 
**audience** | **str** |  | 
**tone** | **str** |  | 
**context** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.ai_bio_request import AiBioRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AiBioRequest from a JSON string
ai_bio_request_instance = AiBioRequest.from_json(json)
# print the JSON string representation of the object
print(AiBioRequest.to_json())

# convert the object into a dict
ai_bio_request_dict = ai_bio_request_instance.to_dict()
# create an instance of AiBioRequest from a dict
ai_bio_request_from_dict = AiBioRequest.from_dict(ai_bio_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


