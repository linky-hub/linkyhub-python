# SocialConnectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**platform** | **str** |  | 
**handle** | **str** | A handle or profile URL. | 

## Example

```python
from linkyhub_api.models.social_connect_request import SocialConnectRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SocialConnectRequest from a JSON string
social_connect_request_instance = SocialConnectRequest.from_json(json)
# print the JSON string representation of the object
print(SocialConnectRequest.to_json())

# convert the object into a dict
social_connect_request_dict = social_connect_request_instance.to_dict()
# create an instance of SocialConnectRequest from a dict
social_connect_request_from_dict = SocialConnectRequest.from_dict(social_connect_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


