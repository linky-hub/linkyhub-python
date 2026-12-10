# PagesLockRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**password** | **str** | At least 8 characters; null unlocks the page. | [optional] 
**hint** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_lock_request import PagesLockRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesLockRequest from a JSON string
pages_lock_request_instance = PagesLockRequest.from_json(json)
# print the JSON string representation of the object
print(PagesLockRequest.to_json())

# convert the object into a dict
pages_lock_request_dict = pages_lock_request_instance.to_dict()
# create an instance of PagesLockRequest from a dict
pages_lock_request_from_dict = PagesLockRequest.from_dict(pages_lock_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


