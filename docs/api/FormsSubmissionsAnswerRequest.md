# FormsSubmissionsAnswerRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**answer** | **str** |  | 
**public** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.forms_submissions_answer_request import FormsSubmissionsAnswerRequest

# TODO update the JSON string below
json = "{}"
# create an instance of FormsSubmissionsAnswerRequest from a JSON string
forms_submissions_answer_request_instance = FormsSubmissionsAnswerRequest.from_json(json)
# print the JSON string representation of the object
print(FormsSubmissionsAnswerRequest.to_json())

# convert the object into a dict
forms_submissions_answer_request_dict = forms_submissions_answer_request_instance.to_dict()
# create an instance of FormsSubmissionsAnswerRequest from a dict
forms_submissions_answer_request_from_dict = FormsSubmissionsAnswerRequest.from_dict(forms_submissions_answer_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


