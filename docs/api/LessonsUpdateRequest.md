# LessonsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**body** | **str** |  | [optional] 
**video_url** | **str** |  | [optional] 
**is_preview** | **bool** | Readable by anyone, as the course sample. | [optional] 

## Example

```python
from linkyhub_api.models.lessons_update_request import LessonsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LessonsUpdateRequest from a JSON string
lessons_update_request_instance = LessonsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(LessonsUpdateRequest.to_json())

# convert the object into a dict
lessons_update_request_dict = lessons_update_request_instance.to_dict()
# create an instance of LessonsUpdateRequest from a dict
lessons_update_request_from_dict = LessonsUpdateRequest.from_dict(lessons_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


