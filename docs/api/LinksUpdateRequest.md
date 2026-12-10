# LinksUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destination** | **str** |  | [optional] 
**title** | **str** |  | [optional] 
**is_active** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.links_update_request import LinksUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LinksUpdateRequest from a JSON string
links_update_request_instance = LinksUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(LinksUpdateRequest.to_json())

# convert the object into a dict
links_update_request_dict = links_update_request_instance.to_dict()
# create an instance of LinksUpdateRequest from a dict
links_update_request_from_dict = LinksUpdateRequest.from_dict(links_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


