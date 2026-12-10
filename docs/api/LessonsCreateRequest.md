# LessonsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**body** | **str** |  | [optional] 
**video_url** | **str** |  | [optional] 
**is_preview** | **bool** | Readable by anyone, as the course sample. | [optional] 

## Example

```python
from linkyhub_api.models.lessons_create_request import LessonsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LessonsCreateRequest from a JSON string
lessons_create_request_instance = LessonsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(LessonsCreateRequest.to_json())

# convert the object into a dict
lessons_create_request_dict = lessons_create_request_instance.to_dict()
# create an instance of LessonsCreateRequest from a dict
lessons_create_request_from_dict = LessonsCreateRequest.from_dict(lessons_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


