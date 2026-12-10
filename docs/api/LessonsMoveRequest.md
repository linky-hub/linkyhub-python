# LessonsMoveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**before_id** | **str** |  | 
**after_id** | **str** |  | 

## Example

```python
from linkyhub_api.models.lessons_move_request import LessonsMoveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LessonsMoveRequest from a JSON string
lessons_move_request_instance = LessonsMoveRequest.from_json(json)
# print the JSON string representation of the object
print(LessonsMoveRequest.to_json())

# convert the object into a dict
lessons_move_request_dict = lessons_move_request_instance.to_dict()
# create an instance of LessonsMoveRequest from a dict
lessons_move_request_from_dict = LessonsMoveRequest.from_dict(lessons_move_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


