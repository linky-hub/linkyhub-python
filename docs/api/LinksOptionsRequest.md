# LinksOptionsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expired_url** | **str** |  | [optional] 
**rules** | [**LinksOptionsRequestRules**](LinksOptionsRequestRules.md) |  | [optional] 
**password** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.links_options_request import LinksOptionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LinksOptionsRequest from a JSON string
links_options_request_instance = LinksOptionsRequest.from_json(json)
# print the JSON string representation of the object
print(LinksOptionsRequest.to_json())

# convert the object into a dict
links_options_request_dict = links_options_request_instance.to_dict()
# create an instance of LinksOptionsRequest from a dict
links_options_request_from_dict = LinksOptionsRequest.from_dict(links_options_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


