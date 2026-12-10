# DealsNotesCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**note** | **str** |  | 

## Example

```python
from linkyhub_api.models.deals_notes_create_request import DealsNotesCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DealsNotesCreateRequest from a JSON string
deals_notes_create_request_instance = DealsNotesCreateRequest.from_json(json)
# print the JSON string representation of the object
print(DealsNotesCreateRequest.to_json())

# convert the object into a dict
deals_notes_create_request_dict = deals_notes_create_request_instance.to_dict()
# create an instance of DealsNotesCreateRequest from a dict
deals_notes_create_request_from_dict = DealsNotesCreateRequest.from_dict(deals_notes_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


