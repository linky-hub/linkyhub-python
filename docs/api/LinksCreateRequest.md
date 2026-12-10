# LinksCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destination** | **str** |  | 
**slug** | **str** |  | [optional] 
**title** | **str** |  | [optional] 
**utm_source** | **str** |  | [optional] 
**utm_medium** | **str** |  | [optional] 
**utm_campaign** | **str** |  | [optional] 
**utm_term** | **str** |  | [optional] 
**utm_content** | **str** |  | [optional] 
**expires_at** | **datetime** | After this the link stops redirecting. | [optional] 

## Example

```python
from linkyhub_api.models.links_create_request import LinksCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LinksCreateRequest from a JSON string
links_create_request_instance = LinksCreateRequest.from_json(json)
# print the JSON string representation of the object
print(LinksCreateRequest.to_json())

# convert the object into a dict
links_create_request_dict = links_create_request_instance.to_dict()
# create an instance of LinksCreateRequest from a dict
links_create_request_from_dict = LinksCreateRequest.from_dict(links_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


