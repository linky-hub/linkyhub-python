# PagesMotionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**motion** | [**PagesThemeRequestThemeMotion**](PagesThemeRequestThemeMotion.md) |  | 

## Example

```python
from linkyhub_api.models.pages_motion_request import PagesMotionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesMotionRequest from a JSON string
pages_motion_request_instance = PagesMotionRequest.from_json(json)
# print the JSON string representation of the object
print(PagesMotionRequest.to_json())

# convert the object into a dict
pages_motion_request_dict = pages_motion_request_instance.to_dict()
# create an instance of PagesMotionRequest from a dict
pages_motion_request_from_dict = PagesMotionRequest.from_dict(pages_motion_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


