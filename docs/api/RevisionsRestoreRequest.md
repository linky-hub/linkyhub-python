# RevisionsRestoreRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to_draft** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.revisions_restore_request import RevisionsRestoreRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RevisionsRestoreRequest from a JSON string
revisions_restore_request_instance = RevisionsRestoreRequest.from_json(json)
# print the JSON string representation of the object
print(RevisionsRestoreRequest.to_json())

# convert the object into a dict
revisions_restore_request_dict = revisions_restore_request_instance.to_dict()
# create an instance of RevisionsRestoreRequest from a dict
revisions_restore_request_from_dict = RevisionsRestoreRequest.from_dict(revisions_restore_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


